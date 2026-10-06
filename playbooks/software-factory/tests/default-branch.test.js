import { afterEach, beforeEach, expect, test } from "bun:test";
import * as zod from "@oh-my-pi/omptype/zod";
import { execFileSync, spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import softwareFactory from "../omp-extension.ts";

let directory, repo, hooks, ctx;
function git(...args) {
  return execFileSync("git", ["-C", repo, ...args], { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim();
}
async function call(text, toolName = "bash", extra = {}, context = ctx) {
  return hooks.tool_call({ toolName, toolCallId: "guard", input: {
    ...(toolName === "bash" ? { command: text } : { code: text }), ...extra,
  } }, context);
}
beforeEach(() => {
  directory = mkdtempSync(join(tmpdir(), "playbook-default-branch-"));
  repo = join(directory, "main-checkout"); mkdirSync(repo);
  git("init", "-q", "-b", "main");
  git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-q", "--allow-empty", "-m", "base");
  git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main");
  mkdirSync(join(repo, "docs")); writeFileSync(join(repo, "docs/user-approvals.json"), "{}");
  hooks = {};
  softwareFactory({ zod, registerTool() {}, registerCommand() {}, on(event, handler) { hooks[event] = handler; } });
  ctx = { cwd: repo, agent: { kind: "main", id: "Main" } };
});
afterEach(() => rmSync(directory, { recursive: true, force: true }));

test("default-branch push refspecs and PR merges share one refusal; ordinary review pushes pass", async () => {
  git("switch", "-q", "-c", "review/topic");
  let reason;
  for (const command of [
    "git push origin main", "git push origin HEAD:main", "git push origin +HEAD:main",
    "git push --force origin HEAD:refs/heads/main", "git push -f origin review/topic:main",
    "git push --repo=origin HEAD:main", "git push origin :main", "git push origin --delete main",
    "git push origin 'refs/heads/*:refs/heads/*'", "git push origin --all", "git push origin --mirror",
    "git -c remote.origin.push=HEAD:main push origin", "gh pr merge 42", "gh pr merge --squash --auto",
    "git switch main && git merge review/topic", "git checkout main; git merge --ff-only review/topic",
    "bash -c 'git push origin HEAD:main'",
    "if true; then git push origin HEAD:main; fi",
    "git push --force-with-lease origin +HEAD:main",
  ]) {
    const refusal = await call(command);
    expect(refusal?.block, command).toBe(true);
    reason ??= refusal.reason;
    expect(refusal.reason).toBe(reason);
  }
  expect(reason).toContain("own shell or GitHub UI");
  for (const command of [
    "git push -u origin review/topic", "git push origin HEAD:review/topic", "git push origin +HEAD:review/topic",
    "git push origin main:review/topic", "git push origin --tags", "git push origin refs/tags/main",
    "git -c user.name=Test push origin review/topic", "git fetch origin", "git merge origin/main",
    "echo 'git push origin main'", "git add docs/user-approvals.json", "git commit -m 'Record approvals'",
  ]) expect(await call(command), command).toBeUndefined();
}, 15_000);

test("merge guard follows checkout branch and explicit shell working directories", async () => {
  expect((await call("git merge --ff-only review/topic"))?.block).toBe(true);
  expect(await call("git merge --abort")).toBeUndefined();
  const linked = join(directory, "outside-session");
  git("worktree", "add", "-q", "-b", "review/session", linked);
  const childContext = { ...ctx, cwd: linked, agent: { kind: "subagent", id: "Worker" } };
  mkdirSync(join(linked, "docs")); writeFileSync(join(linked, "docs/user-approvals.json"), "{}");
  expect(await call("git merge origin/main", "bash", {}, childContext)).toBeUndefined();
  expect((await call(`git -C '${repo}' merge review/session`, "bash", {}, childContext))?.block).toBe(true);
  expect((await call("git merge review/session", "bash", { cwd: repo }, childContext))?.block).toBe(true);
  expect((await call(`cd '${repo}' && git merge review/session`, "bash", {}, childContext))?.block).toBe(true);
  expect((await call("git push origin HEAD:main", "bash", {}, childContext))?.block).toBe(true);
  expect((await call(`subprocess.run(["git", "merge", "review/session"], cwd="${repo}")`,
    "eval", {}, childContext))?.block).toBe(true);
  expect((await call(`execFileSync("git", ["merge", "review/session"], { cwd: "${repo}" });`,
    "eval", {}, childContext))?.block).toBe(true);
});

test("eval literal shell and argv calls cannot perform guarded mutations", async () => {
  git("switch", "-q", "-c", "review/topic");
  for (const code of [
    'await Bun.$`git push origin HEAD:main`',
    'await Bun.$`gh pr merge 12 --merge`',
    'subprocess.run(["git", "push", "origin", "+HEAD:main"])',
    'execFileSync("git", ["push", "origin", "HEAD:main"])',
    'Bun.spawn(["git", "push", "origin", "HEAD:main"])',
    'subprocess.run("git push --force origin HEAD:main", shell=True)',
  ]) expect((await call(code, "eval"))?.block, code).toBe(true);
  for (const code of ['await Bun.$`git push origin HEAD:review/topic`',
    'subprocess.run(["git", "push", "origin", "review/topic"])'])
    expect(await call(code, "eval"), code).toBeUndefined();
});

test("implicit pushes resolve config/upstream locally, custom defaults use origin HEAD, unknown fails closed", async () => {
  git("switch", "-q", "-c", "review/topic");
  git("config", "push.default", "current");
  expect(await call("git push origin")).toBeUndefined();
  git("config", "push.default", "upstream");
  git("config", "branch.review/topic.remote", "origin");
  git("config", "branch.review/topic.merge", "refs/heads/main");
  expect((await call("git push"))?.block).toBe(true);
  git("config", "remote.origin.push", "HEAD:main");
  expect((await call("git push origin"))?.block).toBe(true);
  git("config", "remote.origin.push", "HEAD:review/topic");
  expect(await call("git push origin")).toBeUndefined();
  git("branch", "-m", "main", "trunk");
  git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk");
  expect((await call("git push origin HEAD:trunk"))?.block).toBe(true);
  expect(await call("git push origin HEAD:review/topic")).toBeUndefined();
  git("symbolic-ref", "--delete", "refs/remotes/origin/HEAD");
  expect((await call("git push origin HEAD:review/topic"))?.block).toBe(true);
  expect((await call("git merge trunk"))?.block).toBe(true);
});

test("conventional local fallback and marker opt-in work without network or approval bypass", async () => {
  git("symbolic-ref", "--delete", "refs/remotes/origin/HEAD");
  expect((await call("git push origin HEAD:main"))?.block).toBe(true);
  // No developer chat answer bypasses this boundary; their authorized path is external.
  await hooks.input({}, ctx);
  expect((await call("gh pr merge 42"))?.block).toBe(true);
  rmSync(join(repo, "docs/user-approvals.json"));
  for (const command of ["git push origin HEAD:main", "git merge review/topic", "gh pr merge 42"])
    for (const tool of ["bash", "eval"]) expect(await call(command, tool)).toBeUndefined();
});

test("finding 1: path checkouts retain the current branch; previous switches fail closed", async () => {
  writeFileSync(join(repo, "file"), "tracked\n"); git("add", "file");
  git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "file");
  git("branch", "topic");
  for (const command of ["git checkout -- file && git merge topic", "git checkout HEAD -- file && git merge topic",
    "git checkout - && git merge topic", "git checkout '@{-1}' && git merge topic"])
    expect((await call(command))?.block, command).toBe(true);
});

test("finding 2: combined shell command options recurse for shell and eval calls", async () => {
  for (const shell of ["bash", "sh", "zsh"])
    for (const command of ["git push origin HEAD:main", "gh pr merge 42"]) {
      expect((await call(`${shell} -lc '${command}'`))?.block).toBe(true);
      expect((await call(`subprocess.run(["${shell}", "-lc", "${command}"])`, "eval"))?.block).toBe(true);
    }
});

test("finding 3: wrapper options cannot hide the executable", async () => {
  for (const command of ["command -p git push origin main", "env -i git push origin main"])
    expect((await call(command))?.block, command).toBe(true);
});

test("finding 4: literal shell eval recurses", async () => {
  expect((await call("eval 'git push origin main'"))?.block).toBe(true);
  expect(await call("eval 'git push origin HEAD:review/topic'")).toBeUndefined();
});

test("finding 5: subshell directory changes do not leak into the parent", async () => {
  const linked = join(directory, "linked");
  git("worktree", "add", "-q", "-b", "topic", linked);
  expect((await call(`(cd '${linked}'; git log -1); git merge topic`))?.block).toBe(true);
});

test("finding 6: remote mirror configuration overrides implicit current pushes", async () => {
  git("switch", "-qc", "topic"); git("config", "push.default", "current");
  git("config", "remote.origin.mirror", "true");
  expect((await call("git push origin"))?.block).toBe(true);
});

test("finding 7: gh global repository options do not hide PR merge", async () => {
  for (const command of ["gh -R owner/repo pr merge 1", "gh --repo=owner/repo pr merge 1"])
    expect((await call(command))?.block).toBe(true);
});

test("finding 8: environment repository overrides fail closed", async () => {
  const linked = join(directory, "linked");
  git("worktree", "add", "-q", "-b", "topic", linked);
  expect((await call(`GIT_WORK_TREE='${repo}' GIT_DIR='${repo}/.git' git merge topic`,
    "bash", { cwd: linked }))?.block).toBe(true);
});

test("finding 9: Python eval shell escapes and assignments are guarded", async () => {
  for (const command of ["git push origin HEAD:main", "gh pr merge 42"])
    for (const code of [`!${command}`, `x = !${command}`, `!bash -lc '${command}'`])
      expect((await call(code, "eval", { language: "py" }))?.block, code).toBe(true);
});

test("finding 10: heredoc bodies are data, but following commands are checked", async () => {
  const data = "cat <<'EOF'\ngit push origin main\nEOF";
  expect(await call(data)).toBeUndefined();
  expect((await call(`${data}\ngit push origin main`))?.block).toBe(true);
  expect((await call("cat <<EOF\n$(git push origin main)\nEOF"))?.block).toBe(true);
});

test("finding 11: eval constants do not execute commands", async () => {
  for (const code of ['console.log("git push origin main")', 'print("git push origin main")',
    'const note = "Bun.$`git push origin main`"; console.log(note)',
    'print("""example:\n!git push origin main\n""")'])
    expect(await call(code, "eval")).toBeUndefined();
});

test("finding 12: eval calls use only their own literal cwd", async () => {
  const linked = join(directory, "linked");
  git("worktree", "add", "-q", "-b", "topic", linked);
  mkdirSync(join(linked, "docs")); writeFileSync(join(linked, "docs/user-approvals.json"), "{}");
  for (const code of [`subprocess.run(["git","merge","main"], cwd="${linked}")`,
    `execFileSync("git", ["merge", "main"], { cwd: "${linked}" })`,
    `await Bun.$\`git merge main\`.cwd("${linked}")`])
    expect(await call(code, "eval")).toBeUndefined();
  expect((await call(`subprocess.run(["git","merge","main"], cwd="${linked}")\nsubprocess.run(["git","merge","topic"])`,
    "eval"))?.block).toBe(true);
  for (const code of [`os.chdir("${repo}")\n!git merge topic`,
    `process.chdir("${repo}"); await Bun.$\`git merge topic\``])
    expect((await call(code, "eval", {}, { ...ctx, cwd: linked }))?.block, code).toBe(true);
});

test("finding 13: simple triangular pushes target the current branch on the selected remote", async () => {
  git("switch", "-qc", "topic"); git("config", "push.default", "simple");
  git("config", "branch.topic.remote", "origin"); git("config", "branch.topic.merge", "refs/heads/main");
  git("config", "remote.pushDefault", "review");
  expect(await call("git push")).toBeUndefined();
  expect((await call("git push origin"))?.block).toBe(true);
});

test("finding 14: hook bash cwd expands the home directory", async () => {
  const home = join(directory, "home"), project = join(home, "project");
  mkdirSync(home); git("worktree", "add", "-q", "-b", "topic", project);
  const originalHome = process.env.HOME;
  try {
    process.env.HOME = home;
    expect(await call("git merge main", "bash", { cwd: "~/project" })).toBeUndefined();
  } finally { process.env.HOME = originalHome; }
});

test("round 2 finding 1: pull cannot merge into the default branch", async () => {
  expect((await call("git pull --no-rebase origin review/x"))?.block).toBe(true);
  git("switch", "-qc", "review/x");
  expect(await call("git pull --no-rebase origin main")).toBeUndefined();
});

test("round 2 finding 2: literal executions retain earlier branch switches", async () => {
  git("switch", "-qc", "review/x");
  for (const [code, tool] of [
    ['subprocess.run(["git","switch","main"]); subprocess.run(["git","merge","origin/review/x"])', "eval"],
    ["eval 'git switch main'; git merge origin/review/x", "bash"],
  ]) expect((await call(code, tool))?.block, code).toBe(true);
});

test("round 2 finding 3: gh API merge endpoints are guarded", async () => {
  for (const command of ["gh api --method PUT repos/o/r/pulls/42/merge",
    "gh api -X POST repos/o/r/merges -f base=main -f head=x"])
    expect((await call(command))?.block, command).toBe(true);
  expect((await call('subprocess.run(["gh","api","--method","PUT","repos/o/r/pulls/42/merge"])', "eval"))?.block).toBe(true);
  expect(await call("gh api --method GET repos/o/r/pulls/42/merge")).toBeUndefined();
});

test("round 2 finding 4: @ refspecs resolve to HEAD", async () => {
  for (const command of ["git push origin @", "git push origin +@"])
    expect((await call(command))?.block, command).toBe(true);
  git("switch", "-qc", "review/x");
  expect(await call("git push origin @")).toBeUndefined();
});

test("round 2 finding 5: branch renames and resets affect subsequent pushes", async () => {
  git("switch", "-qc", "review/x");
  for (const command of ["git branch -M main; git push origin HEAD",
    "git branch -m main; git push origin HEAD", "git checkout -B main; git push origin HEAD",
    "git switch -C main; git push origin HEAD"])
    expect((await call(command))?.block, command).toBe(true);
});

test("round 2 finding 6: branch creation option spellings permit review merges", async () => {
  for (const command of ["git switch --create=review/new; git merge origin/main",
    "git checkout -qb review/new; git merge origin/main",
    "git switch -creview/new; git merge origin/main"])
    expect(await call(command), command).toBeUndefined();
});

function checker(text) {
  return spawnSync("python3", ["-B", new URL("../scripts/check-default-branch.py", import.meta.url).pathname,
    "--cwd", repo, "--kind", "bash"], { input: text, encoding: "utf8", timeout: 2000 });
}

test("round 2 finding 7: oversized eligible input is refused before tokenization", async () => {
  const command = `echo git push ${"x".repeat(4_000_000)}`;
  const result = checker(command);
  expect(result.error).toBeUndefined();
  expect(result.status).toBe(0);
  expect(JSON.parse(result.stdout)).toEqual({ blocked: true });
  expect((await call(command))?.block).toBe(true);
});

test("round 2 finding 8: deeply nested eval fails closed without a recursion crash", async () => {
  const command = `${"eval ".repeat(1100)}echo git push origin main`;
  const result = checker(command);
  expect(result.status, result.stderr).toBe(0);
  expect(JSON.parse(result.stdout)).toEqual({ blocked: true });
  expect((await call(command))?.block).toBe(true);
});

test("round 2 finding 9: data-consuming commands do not execute search arguments", async () => {
  for (const command of ["grep -r 'git push' docs/", "rg 'git push' docs/",
    "sed -n '/git push/p' docs/file", "awk '/git push/' docs/file", "git log --grep='git push'"])
    expect(await call(command), command).toBeUndefined();
  const result = spawnSync("python3", ["-B", new URL("../scripts/check-default-branch.py", import.meta.url).pathname,
    "--cwd", directory, "--kind", "bash"], { input: "grep -r 'git push' docs/", encoding: "utf8" });
  expect(result.status).toBe(0); expect(JSON.parse(result.stdout)).toEqual({ blocked: false });
});

test("rename workflow: current-branch rename permits named review pushes", async () => {
  git("switch", "-qc", "review/start");
  for (const rename of ["-m", "-M", "--move", "--move --force"])
    for (const destination of ["review/better", "HEAD", "@"])
      expect(await call(`git branch ${rename} review/better && git push -u origin ${destination}`),
        `${rename}: ${destination}`).toBeUndefined();
}, 15_000);

test("rename workflow: renaming other branches only changes relevant current-branch state", async () => {
  git("switch", "-qc", "review/start"); git("branch", "review/other");
  expect(await call("git branch -m review/other review/elsewhere; git push origin HEAD")).toBeUndefined();
  expect(await call("git branch -m review/start review/better; git push origin HEAD")).toBeUndefined();
  expect((await call("git branch -M review/start main; git push origin HEAD"))?.block).toBe(true);
  expect((await call("git branch -M review/other review/start; git push origin HEAD"))?.block).toBe(true);
});

test("rename workflow: uncertainty does not override an explicit non-default destination", async () => {
  git("switch", "-qc", "review/start");
  for (const destination of ["review/better", "HEAD:refs/heads/review/better"])
    expect(await call(`git branch -m "$next"; git push origin ${destination}`), destination).toBeUndefined();
  for (const destination of ["HEAD", "@", "main"])
    expect((await call(`git branch -m "$next"; git push origin ${destination}`))?.block, destination).toBe(true);
  expect((await call('git branch -m "$next"; git push origin'))?.block).toBe(true);
  git("config", "remote.origin.push", "HEAD:review/better");
  expect((await call('git branch -m "$next"; git push origin'))?.block).toBe(true);
  expect((await call('git branch -m review/better; git push origin'))?.block).toBe(true);
});

test("rename workflow: every current-branch rename to main retains the default guard", async () => {
  git("switch", "-qc", "review/start");
  for (const rename of ["--move", "--move --force", "-m", "-M"])
    expect((await call(`git branch ${rename} main; git push origin HEAD`))?.block, rename).toBe(true);
});
