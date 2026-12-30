# Working with several agents

These rules are adapted from poteto's [Noodle](https://github.com/poteto/noodle) and [how](https://github.com/poteto/how).

The research pipeline is in `SKILL.md`, under "Agents". This file covers the rules behind it, and other kinds of work.

## Should I use more than one agent?

Use one agent unless a rule below applies. Starting, briefing and merging agents takes time and tokens.

| Situation | Use |
|---|---|
| Small task, or steps that depend on each other | One agent |
| Three or more independent angles or files | Parallel agents, up to six |
| Judging finished work | A separate reviewer, ideally another AI model |

Before running in parallel, ask: **does any agent need another's output?** If yes, run them in order.

## Rules

1. **Hand over files, not chat.** The lead saves each step's result, so the next step can start from the file.
2. **One job per agent.** A fresh agent with a short brief beats one long session.
3. **Brief it fully.** Goal, input file, limits, output format, and what "done" means. It cannot see this conversation.
4. **Many readers, one writer.** Research and review agents only read. One agent merges and edits.
5. **The maker never judges.**
6. **Check the output, not the report.** Open the file. Agents describe what they meant to do.
7. **One question at a time.** Finish it before starting the next.
8. **Stop after two failures.** Do not retry a third time without changing the approach.
9. **People own the decisions.** Stop at the points listed in `SKILL.md`.

## Roles

| Role | Reads | Writes | Can edit the work? |
|---|---|---|---|
| Lead | Everything | `notes/plan.md`, final text | Yes |
| Researcher, one per angle | Its brief | Nothing. Returns findings to the lead | No |
| Triangulator | Merged findings and their sources | Nothing. Returns corrections | No |
| Critic | Checked findings only | Nothing. Returns problems | No |
| Experimenter | `notes/plan.md` | Notebook or script | Yes |
| Reviewer, one per lens | The work and its intent | `reviews/` | No |

The lead saves the merged and checked findings to `notes/findings.md`.

## Brief template for other work

```
Goal: <one sentence>
Read: <file>
Do not: <limits>
Write: <file, in this format>
Done when: <a check that can be seen>
If you cannot confirm something, say so. Do not guess.
```

## In each tool

| Tool | Parallel work | Independent review |
|---|---|---|
| Claude Code | Subagents | `scripts/review.py --with codex` or `gemini` |
| Codex | Subagents if available, otherwise in order | `scripts/review.py --with claude` or `gemini` |
| Gemini CLI | Subagents if available, otherwise in order | `scripts/review.py --with claude` or `codex` |
| Claude app | Subagents if available, otherwise in order | A fresh subagent or a new chat |

Do not name a fixed model version in a brief or script. Use the tool's default, unless I choose one.
