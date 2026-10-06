#!/usr/bin/env python3
"""Exercise every tool and capability in an immutable installed OMP package, without a model turn."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def snapshot(root):
    """Include directories and symlinks so even empty new cache directories fail."""
    return {path.relative_to(root).as_posix():
            ('link', os.readlink(path)) if path.is_symlink() else
            ('directory', None) if path.is_dir() else
            ('file', hashlib.sha256(path.read_bytes()).hexdigest())
            for path in root.rglob('*')}


def permissions(root, writable):
    for path in [root, *root.rglob('*')]:
        if not path.is_symlink():
            mode = path.stat().st_mode
            path.chmod(mode | stat.S_IWUSR if writable else mode & ~0o222)


def main():
    omp = shutil.which('omp')
    if not omp:
        sys.exit('OMP load check unavailable: omp is not installed or not on PATH.')
    with tempfile.TemporaryDirectory(prefix='playbook-omp-load-') as directory:
        base = Path(directory)
        package = base / 'pinned-package'
        # Development artifacts are not part of an installed package. In particular,
        # start with no bytecode so import side effects cannot hide in existing caches.
        shutil.copytree(ROOT, package, ignore=shutil.ignore_patterns('node_modules', '__pycache__', '*.pyc'))
        expected = re.findall(r'^\s+name: "([^"]+)",', (package / 'omp-extension.ts').read_text(), re.MULTILINE)
        agents = [path.stem for path in (package / 'agents').glob('*.md')]
        skills = [path.parent.name for path in (package / 'skills').glob('*/SKILL.md')]
        consumer = base / 'consumer'
        (consumer / 'docs').mkdir(parents=True)
        subprocess.run(['git', '-C', str(consumer), 'init', '-q', '-b', 'main'], check=True)
        subprocess.run(['git', '-C', str(consumer), '-c', 'user.name=Test',
                        '-c', 'user.email=test@example.invalid', 'commit', '-q',
                        '--allow-empty', '-m', 'Immutable guard fixture'], check=True)
        subprocess.run(['git', '-C', str(consumer), 'symbolic-ref',
                        'refs/remotes/origin/HEAD', 'refs/remotes/origin/main'], check=True)
        (consumer / 'docs/user-approvals.json').write_text('{}\n')
        (consumer / 'docs/product-vision.md').write_text('---\nstate: draft\nrevision: vision-r1\n---\n\n# Product vision\n\nFixture.\n')
        (consumer / 'implementation-plan.md').write_text(
            '# Plan\n\n### T01 — Save result\n- Depends on: none\n'
            '- Targets: `src/result.py` (create)\n- Change: Save the result.\n'
            '- Done when: The result is saved.\n- Verify: Read the saved result.\n')
        tdd = consumer / 'docs/features/fixture/tdd.md'
        tdd.parent.mkdir(parents=True)
        tdd.write_text('---\nstate: draft\nrevision: tdd-r1\n---\n\n# Design\n\nFixture.\n')
        (consumer / 'docs/agent-approvals.json').write_text(json.dumps({
            'docs/features/fixture/tdd.md': {'hash': '0' * 64, 'evidence': 'Fixture acceptance to revoke.'}}))
        sessions = base / 'sessions'
        sessions.mkdir()
        agent = base / 'agent'
        agent.mkdir()
        (agent / 'models.yml').write_text(
            'providers:\n  sandbox-dead:\n    baseUrl: http://127.0.0.1:9/v1\n'
            '    auth: none\n    api: openai-completions\n    models:\n'
            '      - id: sandbox-null\n        name: Sandbox (no backend)\n'
            '        reasoning: false\n        input: [text]\n')
        (agent / 'config.yml').write_text('skills:\n  enableSkillCommands: true\n')
        env = {'PATH': os.environ.get('PATH', os.defpath), 'HOME': directory,
               'PI_CODING_AGENT_DIR': str(agent), 'PI_PROXY': 'http://127.0.0.1:9', 'PI_NO_TITLE': '1'}
        calls = {
            'check_implementation_plan': {'mode': 'json', 'plan': 'implementation-plan.md'},
            'check_doc_status': {'mode': 'json', 'path': 'docs/product-vision.md'},
            'doc_approval': {'mode': 'revoke', 'path': 'docs/features/fixture/tdd.md', 'reason': 'Fixture changed.'},
            'factory_status': {},
            'review_ledger': {'mode': 'request-full', 'path': 'docs/product-vision.md', 'reason': 'Fixture full review.'},
            'collect_agent_runs': {'agent': 'review-skill-agent', 'since': '2026-01-01', 'sessions': str(sessions)},
            'run_check': {'command': 'test -z "${PYTHONDONTWRITEBYTECODE+x}" && printf "consumer command passed\\n"',
                          'cwd': str(consumer), 'expect': 'consumer command passed'},
            'request_developer': {'version': 1, 'kind': 'input', 'title': 'Fixture input',
                                  'context': 'Exercise the installed renderer.', 'question': 'Supply the fixture input?',
                                  'blocking': True, 'intentBasisUnavailableReason': 'Isolated regression fixture.',
                                  'needed': 'The fixture input.'},
        }
        if sorted(calls) != sorted(expected) or not expected:
            sys.exit('OMP load check failed: every declared tool needs an executable fixture.')
        probe = base / 'probe.ts'
        probe.write_text('import playbook from ' + json.dumps(str(package / 'omp-extension.ts')) + ';\n'
                         'export default function(pi) { const tools = [], hooks = {};\n'
                         'playbook(new Proxy(pi, {get(target, key) {\n'
                         'if (key === "registerTool") return tool => tools.push(tool);\n'
                         'if (key === "on") return (event, handler) => { hooks[event] = handler; };\n'
                         'if (key === "registerCommand") return () => {};\n'
                         'const value = target[key]; return typeof value === "function" ? value.bind(target) : value;\n'
                         '}}));\n'
                         'pi.on("session_start", async (_event, ctx) => { try {\n'
                         'const calls = ' + json.dumps(calls) + ';\n'
                         'const registered = pi.getAllTools();\n'
                         'for (const tool of tools) {\n'
                         'if (!registered.some(t => t.name === tool.name)) throw new Error("Not registered: " + tool.name);\n'
                         'const result = await tool.execute("immutable-check", calls[tool.name], undefined, undefined, ctx);\n'
                         'if (result.isError || !["ok", "passed", "revoked", "unchanged"].includes(result.details?.status))\n'
                         'throw new Error(tool.name + ": " + JSON.stringify(result));\n'
                         '}\n'
                         'if (typeof hooks.tool_call !== "function") throw new Error("Missing tool_call hook");\n'
                         'const guarded = await hooks.tool_call({toolName: "bash", toolCallId: "guard-default",\n'
                         'input: {command: "git push origin HEAD:main"}}, ctx);\n'
                         'if (guarded?.block !== true) throw new Error("Default-branch push was not refused");\n'
                         'const allowed = await hooks.tool_call({toolName: "bash", toolCallId: "guard-review",\n'
                         'input: {command: "git push origin HEAD:review/immutable"}}, ctx);\n'
                         'if (allowed !== undefined) throw new Error("Review-branch push was not allowed");\n'
                         'const task = registered.find(t => t.name === "task");\n'
                         'const capabilities = process.env.PLAYBOOK_EXPECT_CAPABILITIES === "1";\n'
                         'for (const name of ' + json.dumps(agents) + ')\n'
                         'if (Boolean(task?.description.includes(name)) !== capabilities) throw new Error("Unexpected agent discovery: " + name);\n'
                         'const commands = pi.getCommands();\n'
                         'for (const name of ' + json.dumps(skills) + ')\n'
                         'if (commands.some(c => c.name === "skill:" + name) !== capabilities) throw new Error("Unexpected skill discovery: " + name);\n'
                         'console.log("PLAYBOOK_CHECK=" + JSON.stringify(tools.map(t => t.name))); process.exit(0);\n'
                         '} catch (error) { console.error(String(error)); process.exit(1); } }); }\n')
        before = snapshot(package)
        permissions(package, False)
        try:
            for entry in [package / 'omp-extension.ts', package]:
                try:
                    result = subprocess.run([omp, '--no-session', '--model', 'sandbox-dead/sandbox-null',
                                             '--no-extensions', '--no-rules', '--no-lsp',
                                             '--extension', str(entry), '--extension', str(probe),
                                             '--mode', 'rpc', '--no-ui'],
                                            cwd=consumer, env={**env, 'PLAYBOOK_EXPECT_CAPABILITIES': str(int(entry == package))},
                                            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
                except subprocess.TimeoutExpired:
                    sys.exit('OMP load check failed: exceeded 60-second deadline; no model prompt was sent.')
                if snapshot(package) != before:
                    sys.exit('OMP load check failed: immutable package changed or acquired new files.')
                match = re.search(r'PLAYBOOK_CHECK=(\[[^\n]+\])', result.stdout)
                if result.returncode != 0 or not match or sorted(json.loads(match[1])) != sorted(expected):
                    sys.exit(f'OMP load check failed for {entry}: tools or capabilities unavailable.\n'
                             + result.stdout + result.stderr)
                if json.loads((consumer / 'docs/agent-approvals.json').read_text()) != {} or not (
                        consumer / '.playbook/reviews/product-vision.json').is_file():
                    sys.exit('OMP load check failed: write exceptions did not persist in the consumer repository.')
            print('OMP read-only load check passed: ' + ', '.join(expected)
                  + f'; file entry: tools only; directory entry: {len(agents)} agents, {len(skills)} skills; default-branch hook exercised; package unchanged (no model turn).')
        finally:
            permissions(package, True)


if __name__ == '__main__':
    main()
