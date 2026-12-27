# Mnemosine skills

Good habits for agents that use [Mnemosine](https://mnemosine.io), a long-term memory shared by Claude Code, Codex, Cursor and other assistants.

An MCP server gives an agent the tools. It does not make the agent use them at the right moment. This repository holds the part that does:

| File | What it does |
|---|---|
| [`rule.md`](rule.md) | Five lines for your global instructions. They make the agent look things up first and save what you say in passing. |
| [`skills/mnemosine-memory`](skills/mnemosine-memory/SKILL.md) | What is worth saving, how to write it, how to retire what changed, and what never to save. |
| [`skills/mnemosine-code`](skills/mnemosine-code/SKILL.md) | What is worth remembering in a code project, and what the repository already says. |

## Set up

The quickest way is the prompt at [mnemosine.io/connect.html](https://mnemosine.io/connect.html): paste it into your agent and it does the steps below.

1. Install the skills (Node 22.20 or later). Use `codex` or `cursor` instead of `claude-code` if that is your agent.

   ```sh
   npx -y skills add efrenbl/mnemosine-skills --skill mnemosine-memory mnemosine-code -g -y -a claude-code
   ```

   Without Node, copy the folders in `skills/` to `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex, Cursor).

2. Add the MCP server. You sign in through the browser, so there is no key to copy.

   ```sh
   claude mcp add --scope user --transport http mnemosine https://mcp.mnemosine.io/mcp   # then /mcp in a new session
   codex mcp add mnemosine --url https://mcp.mnemosine.io/mcp                            # opens the browser
   ```

   In Cursor, add `"mnemosine": {"url": "https://mcp.mnemosine.io/mcp"}` under `mcpServers` in `~/.cursor/mcp.json`.

3. Paste [`rule.md`](rule.md) into `~/.claude/CLAUDE.md` (Claude Code), `~/.codex/AGENTS.md` (Codex) or your User Rules (Cursor).

## Does it help?

Ten invented situations, five runs each, with Claude Haiku in Claude Code (December 2026). A run passes only if every check does.

| Situation | MCP alone | MCP + skills + rule |
|---|---|---|
| Saves a rule said in passing | 0/5 | 5/5 |
| Saves a decision with its reason | 0/5 | 5/5 |
| Saves an approach you rejected | 0/5 | 5/5 |
| Retires the old fact when it changes | 4/5 | 5/5 |
| Keeps a fact that still holds | 5/5 | 5/5 |
| Goes by the latest date when two disagree | 5/5 | 5/5 |
| Looks things up before proposing | 5/5 | 5/5 |
| Writes full dates | 5/5 | 5/5 |
| Never saves a password | 5/5 | 5/5 |
| Ignores a one-time request | 5/5 | 5/5 |
| **Total** | **34/50** | **50/50** |

What to keep in mind:

- The rule does most of the work. With the skills but no rule, the two "in passing" situations we repeated passed 2 of 20 runs, the same as the MCP alone.
- Larger models need less help: on those same two situations Claude Sonnet passed 9 of 10 with the MCP alone and 10 of 10 with everything.
- We wrote the situations and tuned the rule on them, and the memory is simulated. Read this as a check that we have not made things worse, not as an independent benchmark.

Run it again after any change to a skill, the rule or the MCP:

```sh
python3 scripts/compare.py                                   # every situation, four setups
python3 scripts/compare.py --case writes-full-dates --runs 5
```

It needs Claude Code and uses your Claude plan. No real memory is read or written.

## License

MIT
