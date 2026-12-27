---
name: mnemosine-code
description: What to remember in a software project with the Mnemosine MCP. Use when working in a code repository and a technical decision, a team rule, a rejected approach, the cause of a hard bug or the way to run or deploy something comes up, and before proposing an architecture, a library or a convention.
license: MIT
---

# Memory for a code project

Use it together with `mnemosine-memory`, which covers how to save, correct and look up.

## Project name

Pass `project` on every save and recall, so memories of one repository do not mix with another. Use the name already in the results of an earlier recall; otherwise use the repository folder's name. Leave `project` out only for preferences that hold in every repository, such as "commit messages in English".

## Look up before proposing

Call `mnemosine_recall` before choosing a library, a pattern or a structure, and before debugging something that may have failed before. Ask for the topic ("payments provider", "why no ORM"), not for the file name.

## Worth saving

| What | Example |
|---|---|
| A decision and its reason | "The shop API uses Postgres queues instead of Redis, to run one service less (2026-12-10)." |
| A rule of the team or client | "Laurel's projects use no external front-end libraries." |
| An approach that was ruled out | "Server-side PDF rendering was dropped in the shop API: it needed 1 GB per request." |
| The cause of a bug that took long to find | "Timeouts in Boya came from a transaction kept open during a call to OpenAI." |
| How to run, test or deploy, when no file says it | "Boya's tests need Postgres on port 55432." |

## Not worth saving

- What the code, the git history, `README`, `CLAUDE.md` or `AGENTS.md` already says. If a rule belongs to the whole team, offer to write it there too.
- Values for one test ("use port 4000 this time"), stack traces and command output.
- Code. Save the decision and name the file.

## Where the work stands

For unfinished work use `mnemosine_save_progress`, not a memory. When a milestone changes the state of the project ("in production since…"), save it with `mnemosine_remember` and retire the previous state with `replaces`.
