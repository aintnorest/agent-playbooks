#!/usr/bin/env python3
"""Inspect shell/eval commands for default-branch mutations without executing them."""

import argparse
import ast
import fnmatch
import io
import json
import re
import shlex
import subprocess
import sys
import tokenize
from pathlib import Path
sys.dont_write_bytecode = True


from git_environment import clean_git_environment

MAX_COMMAND_CHARS = 64 * 1024
MAX_SHELL_DEPTH = 32


def git(cwd, *args):
    result = subprocess.run(["git", "--no-optional-locks", "-C", str(cwd), *args],
                            capture_output=True, text=True, env=clean_git_environment(), timeout=10)
    return result.stdout.strip() if result.returncode == 0 else ""


def default_branch(cwd):
    remote_head = git(cwd, "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD")
    if remote_head.startswith("refs/remotes/origin/"):
        return remote_head[len("refs/remotes/origin/"):]
    # No network: prefer conventional local/remote branch names, otherwise unknown.
    for name in ("main", "master"):
        if any(git(cwd, "show-ref", "--verify", ref) for ref in
               ("refs/heads/" + name, "refs/remotes/origin/" + name)):
            return name
    return None


def targets_default(refspec, default, branch):
    destination = refspec.lstrip("+").split(":", 1)[-1]
    if not destination:  # ':' is matching branches; 'branch:' uses the source name.
        destination = refspec.lstrip("+").split(":", 1)[0]
        if not destination:
            return True
    if destination.startswith("refs/tags/"):
        return False
    destination = destination.removeprefix("refs/heads/")
    if destination in ("HEAD", "@"):
        destination = branch
    if not default or not destination or re.search(r"[$`{}]", destination):
        return True
    return fnmatch.fnmatchcase(default, destination)


def push_blocked(args, cwd, default, branch, uncertain_config=False):
    positional = []
    remote = None
    tags = False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--all", "--branches", "--mirror"):
            return True
        if arg in ("--tags",):
            tags = True
        elif arg in ("--repo",):
            index += 1
            remote = args[index] if index < len(args) else None
        elif arg.startswith("--repo="):
            remote = arg.split("=", 1)[1]
        elif arg in ("-o", "--push-option", "--receive-pack", "--exec"):
            index += 1
        elif not arg.startswith("-") or arg == ":":
            positional.append(arg)
        index += 1
    if remote is None and positional:
        remote = positional.pop(0)
    if remote is None and branch is None:
        return True  # The selected remote may depend on the unknown branch's config.
    remote = remote or git(cwd, "config", "branch." + branch + ".pushRemote") or git(cwd, "config", "remote.pushDefault") or git(cwd, "config", "branch." + branch + ".remote") or "origin"
    if git(cwd, "config", "--bool", "remote." + remote + ".mirror") == "true":
        return True
    if positional:
        return any(targets_default(spec, default, branch) for spec in positional)
    if tags:
        return False
    if branch is None or uncertain_config:
        return True  # Implicit/configured targets depend on branch identity and migrated config.
    configured = git(cwd, "config", "--get-all", "remote." + remote + ".push")
    if configured:
        return any(targets_default(spec, default, branch) for spec in configured.splitlines())
    mode = git(cwd, "config", "push.default") or "simple"
    if mode == "nothing":
        return False
    if mode == "matching":
        return True
    upstream_remote = git(cwd, "config", "branch." + branch + ".remote") or "origin"
    if mode == "current" or (mode == "simple" and remote != upstream_remote):
        return not default or not branch or branch == default
    if mode not in ("simple", "upstream"):
        return True
    upstream = git(cwd, "config", "branch." + branch + ".merge")
    return targets_default(upstream or branch, default, branch)


def mutation_hint(text):
    return bool(re.search(r"\b(?:git|gh)\b", text) and re.search(r"\b(?:push|pull|merge|merges)\b", text))


class UnknownCommand(ValueError):
    """A recognizable command uses syntax whose destination cannot be resolved."""


def literal_directory(value, cwd):
    if not value or re.search(r"[$`{}]", value):
        raise UnknownCommand("Dynamic working directory")
    here = (cwd / Path(value).expanduser()).resolve()
    if not here.is_dir():
        raise UnknownCommand("Unresolvable working directory")
    return here


def without_heredocs(text):
    """Remove data bodies; unquoted expansion in a body is not modeled."""
    lines = iter(text.splitlines(keepends=True))
    result = []
    for line in lines:
        result.append(line)
        quote = None
        index = 0
        documents = []
        while index < len(line):
            char = line[index]
            if char == "\\" and quote != "'":
                index += 2
                continue
            if quote:
                if char == quote:
                    quote = None
            elif char in "'\"":
                quote = char
            elif line.startswith("<<", index):
                match = re.match(r"<<(-?)\s*('[^']*'|\"[^\"]*\"|[A-Za-z_0-9]+)", line[index:])
                if not match:
                    raise UnknownCommand("Unsupported heredoc")
                raw = match.group(2)
                documents.append((raw.strip("'\""), bool(match.group(1)), raw[0] in "'\""))
                # Keep the header executable, without the redirection operands.
                result[-1] = result[-1].replace(match.group(), "", 1)
                index += len(match.group())
                continue
            index += 1
        for delimiter, tabs, quoted in documents:
            for body in lines:
                if (body.lstrip("\t") if tabs else body).rstrip("\r\n") == delimiter:
                    break
                if not quoted and ("$" in body or "`" in body):
                    raise UnknownCommand("Heredoc expansion")
            else:
                raise UnknownCommand("Unterminated heredoc")
    return "".join(result)


def unwrap(command):
    """Consume only known wrappers/options; retain repository override uncertainty."""
    command = list(command)
    overrides = False
    while command:
        if re.match(r"^[A-Za-z_][A-Za-z_0-9]*=", command[0]):
            overrides |= command[0].startswith("GIT_")
            command.pop(0)
            continue
        wrapper = Path(command[0]).name
        if wrapper in ("if", "then", "elif", "else", "do", "while", "until", "!", "{"):
            command.pop(0)
            continue
        options = {"command": {"-p", "--"}, "exec": {"--"},
                   "env": {"-i", "--ignore-environment", "--"}, "sudo": {"-n", "--"},
                   "time": {"-p", "--"}}
        if wrapper not in options:
            break
        command.pop(0)
        while command and command[0].startswith("-"):
            option = command.pop(0)
            if option not in options[wrapper]:
                raise UnknownCommand("Unsupported wrapper option")
            if option == "--":
                break
    return command, overrides


def switched_branch(operation, args, cwd):
    if operation == "checkout" and "--" in args:
        return None  # checkout [tree-ish] -- paths does not switch branches.
    names, created = [], None
    create_options = {"b", "B"} if operation == "checkout" else {"c", "C"}
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--detach", "-d"):
            return ""
        if arg in ("--create", "--force-create"):
            index += 1
            if index >= len(args):
                return ""
            created = args[index]
        elif arg.startswith(("--create=", "--force-create=")):
            created = arg.split("=", 1)[1]
        elif arg.startswith("-") and arg != "-":
            letters = arg[1:]
            for position, letter in enumerate(letters):
                if letter in create_options:
                    created = letters[position + 1:]
                    if not created:
                        index += 1
                        if index >= len(args):
                            return ""
                        created = args[index]
                    break
                if letter not in ("q", "f"):
                    return ""  # Do not guess the effect of other switch options.
        else:
            names.append(arg)
        index += 1
    name = created if created is not None else (names[0] if names else None)
    if name is None:
        return None
    if not name or re.search(r"[$`{}]", name) or name == "-":
        return ""
    if created is not None:
        return name
    return name if git(cwd, "show-ref", "--verify", "refs/heads/" + name) else ""


def renamed_branch(args, branch):
    """Model literal current-branch moves; unrelated two-name moves leave it alone."""
    moving = any(arg == "--move" or re.fullmatch(r"-[qfmM]*[mM][qfmM]*", arg) for arg in args)
    if not moving:
        return False, branch
    names = []
    options = True
    for arg in args:
        if options and arg == "--":
            options = False
        elif options and arg.startswith("-"):
            if arg not in ("--move", "--force", "--quiet") and not re.fullmatch(r"-[qfmM]+", arg):
                return True, None
        else:
            names.append(arg)
    if len(names) not in (1, 2) or any(not name or re.search(r"[$`{}]", name) for name in names):
        return True, None
    if len(names) == 1:
        return True, names[0]
    old, new = names
    if branch is None or old == branch:
        return True, new if old == branch else None
    if new == branch:
        return True, None  # A force move onto the current name has an uncertain outcome.
    return True, branch


def gh_api_blocked(args):
    """GET is read-only; API writes to merge endpoints always belong to the developer."""
    method, endpoint, fields = None, None, False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("-X", "--method"):
            index += 1
            if index >= len(args):
                raise UnknownCommand("Missing gh API method")
            method = args[index].upper()
        elif arg.startswith("--method="):
            method = arg.split("=", 1)[1].upper()
        elif arg.startswith("-X"):
            method = arg[2:].upper()
        elif arg in ("-f", "-F", "--field", "--raw-field", "--input", "-H", "--header"):
            fields |= arg not in ("-H", "--header")
            index += 1
        elif arg.startswith(("--field=", "--raw-field=", "--input=", "-f", "-F")):
            fields = True
        elif arg.startswith("-"):
            raise UnknownCommand("Unsupported gh API option")
        elif endpoint is None:
            endpoint = arg
        index += 1
    method = method or ("POST" if fields else "GET")
    if method == "GET":
        return False
    if not endpoint or re.search(r"[$`{}]", endpoint):
        return True
    return bool(re.search(r"/merges?(?:/|$|\?)", endpoint))


def data_command(binary, args):
    if binary in ("echo", "printf", "cat", "grep"):
        return True
    if binary == "rg":
        return not any(arg == "--pre" or arg.startswith("--pre=") for arg in args)
    if binary == "awk":
        return not any(re.search(r"\bsystem\s*\(|\|", arg) for arg in args)
    if binary == "sed" and "-n" in args:
        return not any(re.search(r"\be\b", arg) for arg in args)
    return False


def shell_blocked(text, cwd, state=None, depth=0):
    if len(text) > MAX_COMMAND_CHARS or depth >= MAX_SHELL_DEPTH:
        return True
    if state is None:
        state = {"branches": {}}
    try:
        executable = without_heredocs(text).replace("\\\n", "")
        if mutation_hint(executable) and ("$(" in executable or "`" in executable):
            raise UnknownCommand("Shell expansion")
        lexer = shlex.shlex(executable, posix=True, punctuation_chars=";&|()\n")
        lexer.whitespace = " \t\r"
        lexer.whitespace_split = True
        tokens = list(lexer)
        commands, command = [], []
        for token in tokens:
            if token and all(char in ";&|()\n" for char in token):
                commands.append(command)
                commands.extend(token)
                command = []
            else:
                command.append(token)
        commands.append(command)
        branches, scopes = state["branches"], []
        for command in commands:
            if isinstance(command, str):
                if command == "(":
                    scopes.append(cwd)
                elif command == ")":
                    if not scopes:
                        raise UnknownCommand("Unbalanced subshell")
                    cwd = scopes.pop()
                continue
            if not command:
                continue
            original = " ".join(command)
            command, overrides = unwrap(command)
            if not command:
                continue
            binary = Path(command[0]).name
            if binary == "cd":
                if len(command) != 2:
                    raise UnknownCommand("Unsupported cd")
                cwd = literal_directory(command[1], cwd)
                continue
            if binary == "eval":
                if shell_blocked(" ".join(command[1:]), cwd, state, depth + 1):
                    return True
                cwd = state["cwd"]
                continue
            if binary in ("bash", "sh", "zsh"):
                index = 1
                while index < len(command) and command[index].startswith("-"):
                    option = command[index]
                    if not re.fullmatch(r"-[lce]+", option):
                        raise UnknownCommand("Unsupported shell option")
                    index += 1
                    if "c" in option:
                        if index >= len(command):
                            raise UnknownCommand("Missing shell command")
                        if shell_blocked(command[index], cwd, state, depth + 1):
                            return True
                        break
                else:
                    if mutation_hint(original):
                        raise UnknownCommand("Unsupported shell invocation")
                continue
            if binary == "gh":
                index = 1
                while index < len(command) and command[index].startswith("-"):
                    option = command[index]
                    if option in ("-R", "--repo", "--hostname"):
                        index += 2
                    elif option.startswith(("--repo=", "--hostname=", "-R")):
                        index += 1
                    else:
                        raise UnknownCommand("Unsupported gh option")
                if command[index:index + 2] == ["pr", "merge"]:
                    return True
                if command[index:index + 1] == ["api"] and gh_api_blocked(command[index + 1:]):
                    return True
                continue
            if binary != "git":
                if not data_command(binary, command[1:]) and mutation_hint(original):
                    raise UnknownCommand("Unsupported command wrapper")
                continue
            here, index = cwd, 1
            while index < len(command) and command[index].startswith("-"):
                option = command[index]
                if option in ("-C", "-c", "--git-dir", "--work-tree"):
                    index += 1
                    if index >= len(command):
                        raise UnknownCommand("Missing Git option value")
                    if option in ("-C", "--work-tree"):
                        here = literal_directory(command[index], here)
                    if option == "--git-dir" or (option == "-c" and re.match(
                            r"(?:push\.|remote\.|branch\.|alias\.)", command[index])):
                        overrides = True
                elif option.startswith("-C"):
                    here = literal_directory(option[2:], here)
                elif option.startswith("--work-tree="):
                    here = literal_directory(option.split("=", 1)[1], here)
                elif option.startswith(("--git-dir=", "--config-env")):
                    overrides = True
                elif option.startswith("-c"):
                    overrides |= bool(re.match(r"(?:push\.|remote\.|branch\.|alias\.)", option[2:]))
                elif option not in ("--no-optional-locks", "--no-pager", "--literal-pathspecs"):
                    raise UnknownCommand("Unsupported Git option")
                index += 1
            if index >= len(command):
                continue
            operation, args = command[index], command[index + 1:]
            if operation in ("log", "show", "diff", "status", "grep", "blame"):
                continue
            if operation == "branch":
                branch = branches[here] if here in branches else git(here, "symbolic-ref", "--quiet", "--short", "HEAD")
                moving, renamed = renamed_branch(args, branch)
                if moving:
                    branches[here] = renamed
                    if renamed != branch or renamed is None:
                        state.setdefault("uncertain_config", set()).add(here)
                continue
            if operation not in ("push", "pull", "merge", "switch", "checkout"):
                if mutation_hint(original):
                    raise UnknownCommand("Unknown Git operation")
                continue
            if overrides and operation in ("push", "pull", "merge"):
                return True
            branch = branches[here] if here in branches else git(here, "symbolic-ref", "--quiet", "--short", "HEAD")
            if branch is None and operation in ("pull", "merge"):
                return True
            default = default_branch(here)
            if operation == "push" and push_blocked(args, here, default, branch, here in state.get("uncertain_config", ())):
                return True
            if operation in ("pull", "merge") and not any(arg in ("--abort", "--quit") for arg in args):
                if not default or not branch or branch == default:
                    return True
            if operation in ("switch", "checkout"):
                name = switched_branch(operation, args, here)
                if name is not None:
                    branches[here] = name
        state["cwd"] = cwd
        return False
    except ValueError:
        return mutation_hint(text)


PYTHON_EXECUTION = {"subprocess.run", "subprocess.call", "subprocess.check_call",
                    "subprocess.check_output", "subprocess.Popen", "os.system", "os.popen",
                    "__omp_shell"}


def call_name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return call_name(node.value) + "." + node.attr
    return ""


def literal_command(node):
    value = ast.literal_eval(node)
    if isinstance(value, str):
        return value
    if isinstance(value, (list, tuple)) and all(isinstance(item, str) for item in value):
        return shlex.join(value)
    raise UnknownCommand("Nonliteral execution arguments")


def call_contents(text, start):
    """Find a JS call's closing parenthesis without confusing literal punctuation."""
    stack, quote, index = [")"], None, start
    while index < len(text):
        char = text[index]
        if quote:
            if char == "\\":
                index += 2
                continue
            if char == quote:
                quote = None
        elif char in "'\"`":
            quote = char
        elif char in "([{":
            stack.append({"(": ")", "[": "]", "{": "}"}[char])
        elif char in ")]}":
            if not stack or char != stack.pop():
                raise UnknownCommand("Unbalanced execution call")
            if not stack:
                return text[start:index]
        index += 1
    raise UnknownCommand("Unterminated execution call")


def python_shell_escapes(text):
    """Translate runner shell lines while leaving Python string constants alone."""
    protected = set()
    try:
        for token in tokenize.generate_tokens(io.StringIO(text).readline):
            if token.type == tokenize.STRING:
                protected.update(range(token.start[0] + 1, token.end[0] + 1))
    except (tokenize.TokenError, IndentationError):
        pass  # Shell payloads need not be valid Python tokens.
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if index + 1 in protected:
            continue
        escape = re.match(r"^(\s*)(?:[A-Za-z_]\w*\s*=\s*)?!(?![=])(.*)$", line)
        if escape:
            lines[index] = escape.group(1) + "__omp_shell(" + repr(escape.group(2)) + ")"
    return "\n".join(lines)


def eval_sources(text, cwd):
    """Extract execution literals and their own directories, never arbitrary constants."""
    text = python_shell_escapes(text)
    try:
        tree = ast.parse(text)
    except SyntaxError:
        tree = None
    if tree is not None:
        calls = sorted((node for node in ast.walk(tree) if isinstance(node, ast.Call)),
                       key=lambda node: (node.lineno, node.col_offset))
        for node in calls:
            name = call_name(node.func)
            if name in ("os.chdir", "process.chdir"):
                cwd = literal_directory(ast.literal_eval(node.args[0]), cwd)
            javascript = name.split(".")[-1] in ("execFileSync", "execFile", "execSync", "exec", "spawnSync", "spawn")
            if name not in PYTHON_EXECUTION and not javascript:
                continue
            here = cwd
            for keyword in node.keywords:
                if keyword.arg == "cwd":
                    here = literal_directory(ast.literal_eval(keyword.value), cwd)
            if javascript:
                for option in node.args[1:]:
                    if isinstance(option, ast.Dict):
                        for key, value in zip(option.keys, option.values):
                            if call_name(key) == "cwd" or (isinstance(key, ast.Constant) and key.value == "cwd"):
                                here = literal_directory(ast.literal_eval(value), cwd)
            if not node.args:
                raise UnknownCommand("Missing execution arguments")
            if javascript and len(node.args) >= 2 and isinstance(node.args[1], (ast.List, ast.Tuple)):
                arguments = [ast.literal_eval(node.args[0]), *ast.literal_eval(node.args[1])]
                yield shlex.join(arguments), here
            else:
                yield literal_command(node.args[0]), here
        return
    # JS calls are deliberately a small literal-only subset, not a JavaScript evaluator.
    executions = (r"\b(?:[\w$]+\.)*(?P<call>execFileSync|execFile|execSync|exec|spawnSync|spawn|chdir)\s*\("
                  r"|\bBun\.\$\s*`(?P<template>(?:\\.|[^`])*)`")
    literals = r"""//[^\n]*|/\*.*?\*/|'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`"""
    for match in re.finditer(literals + "|" + executions, text, re.S):
        if match.group("call") is None and match.group("template") is None:
            continue
        if match.group("template") is not None:
            command = match.group("template")
            if "${" in command:
                raise UnknownCommand("Dynamic shell template")
            here = cwd
            directory = re.match(r"\s*\.cwd\s*\(", text[match.end():])
            if directory:
                value = call_contents(text, match.end() + directory.end())
                here = literal_directory(ast.literal_eval(value.strip()), cwd)
            yield command, here
            continue
        contents = call_contents(text, match.end())
        if match.group("call") == "chdir":
            cwd = literal_directory(ast.literal_eval(contents.strip()), cwd)
            continue
        here = cwd
        directory = re.search(r"\bcwd\s*:\s*([^,}]+)", contents)
        if directory:
            here = literal_directory(ast.literal_eval(directory.group(1).strip()), cwd)
        literal = re.match(r"\s*(\[(?:[^\[\]]*)\]|'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\")", contents)
        if not literal:
            raise UnknownCommand("Nonliteral JS execution arguments")
        value = ast.literal_eval(literal.group(1))
        rest = contents[literal.end():]
        array = re.match(r"\s*,\s*(\[[^\[\]]*\])", rest)
        if array and isinstance(value, str):
            value = [value, *ast.literal_eval(array.group(1))]
        if isinstance(value, list) and all(isinstance(item, str) for item in value):
            yield shlex.join(value), here
        elif isinstance(value, str):
            yield value, here
        else:
            raise UnknownCommand("Nonliteral JS command")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=("bash", "eval"))
    args = parser.parse_args()
    text = sys.stdin.read()
    try:
        cwd = args.cwd.resolve()
        sources = [(text, cwd)] if args.kind == "bash" else eval_sources(text, cwd)
        state = {"branches": {}}
        blocked = len(text) > MAX_COMMAND_CHARS or any(shell_blocked(source, here, state) for source, here in sources)
    except (ValueError, TypeError, IndexError):
        blocked = mutation_hint(text)
    except (OSError, subprocess.TimeoutExpired) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps({"blocked": blocked}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
