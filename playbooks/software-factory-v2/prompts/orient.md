# Orient: return to a project

**Goal:** I know where I left off in this project and have chosen what to do next.
**Done when:** You have reported where things stand, recommended a next step with evidence, drafted a session goal, and put the choice to me. This session ends at my choice.
**Stop and return early when:** Evidence is inaccessible, or conflicts so badly that no recommendation is possible; otherwise report the conflict, since it's often the most important finding. Also stop when what I want can't be settled from what I said and the repository; return what you know and the smallest question.
**Returns:** Where I left off, a recommendation, a draft goal, and the choice for me, plus any missing prerequisite only I can confirm.
**Not this job:** Changing anything, running experiments, starting the chosen step (it starts in a new session), or setting my priorities.

## Read the process first

Read the software factory's [process](../process.md), at `~/development/projects/agent-playbooks/playbooks/software-factory-v2/process.md` in a local checkout. Use its "Returning to a project" routes. Name the next step with a process step name where one fits; for work in progress, use the governing plan's own step instead. If you can't read the process, say so and stop.

Before investigating, tell me in one line what you'll hand over (the report, a draft goal and the choice) and that this session ends at my choice.

## Investigate without changing anything

Read the repository's instructions and docs, recent git history, branches, worktrees and stashes, and any plans or scratch the current work depends on. Read-only commands such as `git log`, `GIT_OPTIONAL_LOCKS=0 git status`, `git branch --merged`, `git worktree list`, `git stash list` and `git diff` are fine, and so are read-only lookups of what is live (`git ls-remote`, CI, pull request and deployment status, a public page). Builds, tests, installs, fetches, checkouts and experiments are not. Without a shell, read history from the files under `.git/`, and make confirming there are no uncommitted changes a missing prerequisite. Start no other writing work.

If you can start sub-agents, have two read-only sub-agents investigate independently and each draft the report. Then compare their drafts, settle disagreements against the source, keep what only one found, look for what both missed, and write the report yourself. Independent drafts catch what a single investigation misses. Without sub-agents, investigate yourself.

## Report

Follow the standing [communication instruction](../standing/user-communication.md) at `~/development/projects/agent-playbooks/playbooks/software-factory-v2/standing/user-communication.md`; if it isn't already in your instructions, read it first. I remember little of this project. No tables. Label inferences.

The refresher is never a single line: I ran this because I need context back. Give a short paragraph per item. Go deeper the longer it's been since substantive work, meaning features or decisions; dependency updates and other maintenance don't count as recent work. Activity from the last few hours may be another session.

1. **Refresher:** what this project is and who it's for; how it's put together, in a sentence; what I was last trying to do and why; and how far that got, including what is actually live.
2. **State now:** what works, what's broken, and what is in flight. If files or branches changed in the last hour or so, another session may own the work, so confirming that is a missing prerequisite.
3. **Needs my attention:**
   - decisions waiting on me;
   - loose ends worth cleaning up, such as stale docs, leftover branches, stashes or lost work, each with what it is, the cost of leaving it, and a rough size of tidying it.
4. **Route and first step:** the process route that fits, and the first step's missing prerequisites (what it needs before it can start).
5. **Draft session goal:** the process's five parts, specific to this work, with completion evidence I can observe. Say what the session will hand over and what I validate and when; if I haven't said, propose it and include it in the choice. Don't activate it.
6. **The choice:** use your decision tool if you have one, otherwise chat. Offer two to four real options (routes, scopes, or cleanup first), each with strengths, weaknesses and downstream effects, and a recommendation. Mention ruled-out routes in one line. Priority and schedule are mine.

If something you didn't read could change the recommendation, say so in one line at the end. Present the question and end your turn.

My choice ends this session. Reply with the session goal for the option I chose, ready to start a new session with, and do nothing else: the chosen work starts there from that goal, not from this conversation. If I ask to start it here anyway, remind me once that it belongs in a new session; then it's my call.

## What I want to work on

(Optional. Leave blank to have the repository's state suggest it.)
