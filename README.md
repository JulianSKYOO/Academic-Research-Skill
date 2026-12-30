# Academic Research Skills

A skill for professional academic research in machine learning, neural networks and LLMs. It works in Claude Code, the Claude app, Codex and Gemini CLI.

It helps with literature search, explaining papers, experiments, notebooks, figures, review and academic writing in British English.

![Example figures](examples/figures.png)

## Install

### Claude Code, Codex and Gemini CLI

```bash
git clone <this repository's address>
cd Academic-Research-Skill
./install.sh
```

This links the skill into two folders. To update later, run `git pull`.

| Tool | Folder | Start it with |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `/academic-research` |
| Codex | `~/.agents/skills/` | `$academic-research` |
| Gemini CLI | `~/.agents/skills/` | "Use the academic-research skill to ..." |

Start a new session after installing. Check that the skill appears with `/skills` in Claude Code or Codex, or `/skills list` in Gemini CLI.

To share it with one project only, copy `skills/academic-research` into that project's `.claude/skills/` or `.agents/skills/`.

On Windows, copy the folder by hand or run the installer in WSL.

### Claude app

1. Make a ZIP file:
   ```bash
   cd skills && zip -r academic-research.zip academic-research -x '*__pycache__*'
   ```
2. In Claude, turn on code execution in the settings.
3. Open your skills list, choose **Upload a skill**, and pick the ZIP file.

Menu names change, so see [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) if they differ. Upload a new ZIP after each change.

**Using both?** Skills you turn on in the Claude app also load in Claude Code when you sign in with the same account. Then you need only the Codex and Gemini links: `./install.sh agents`.

## Use

Ask in plain words. The skill chooses what to read.

| Goal | Example |
|---|---|
| Literature | "Find work that disputes emergent abilities in LLMs." |
| One paper | "Explain this paper, and what it means for my work." |
| Experiment | "Plan an ablation for my attention model." |
| Code | "Tidy this notebook." |
| Figure | "Plot these five runs. The LSTM is the point." |
| Writing | "Turn this table into a results paragraph." |
| Review | "Review this section before I send it." |

For a whole project: "Use the full sequence for this question: ..." It stops for your approval after the plan.

## How the agents work

For literature questions, the skill runs this pipeline:

**decompose → research in parallel → merge → triangulate → critique → synthesise**

Triangulation checks that each claim matches its source. Critique checks that the overall picture is fair, without seeing the original request. Small questions use one agent. The full steps are in `SKILL.md`, under "Agents".

## Independent review

A second AI tool can review your work, with one reviewer per lens:

```bash
python skills/academic-research/scripts/review.py draft.md --with codex
python skills/academic-research/scripts/review.py result.ipynb --with gemini --lenses sceptic methodologist
```

Reviews are saved in `reviews/`. You need that tool installed and signed in. Your file is sent to its provider, so check your data rules first.

## Check a split

```bash
python skills/academic-research/scripts/check_split.py train.csv val.csv --keys country year --group country --time year
```

It stops when rows are shared, a group is missing from validation, or validation is earlier than training. It needs `pandas`.

## Automate

Run the steps one at a time from a script. Each step reads the file that the last one wrote. Read the plan before running the second line.

```bash
claude -p "Use the academic-research skill. Write notes/plan.md for this question: ..." --permission-mode acceptEdits
claude -p "Use the academic-research skill. Research the plan in notes/plan.md and write notes/findings.md." --permission-mode acceptEdits
python skills/academic-research/scripts/review.py notes/findings.md --with codex
```

`acceptEdits` lets Claude write files without asking. Web search may still need your permission: allow it in your Claude Code settings first. Avoid options that skip all permission checks.

## What is inside

```
install.sh
examples/                  five example figures and their notebook
skills/academic-research/
├── SKILL.md               tasks, sequence, agent pipeline and core rules
├── LICENSE-poteto.txt     licence for the copied files
├── references/
│   ├── research.md        search, sources, explaining papers
│   ├── experiments.md     plans, splits, baselines
│   ├── coding.md          notebook and comment style
│   ├── figures.md         colours, forms, labels
│   ├── writing.md         results, captions, related work
│   ├── review.md          independent review and judgement
│   ├── reviewer-lenses.md three reviewers
│   ├── orchestration.md   working with several agents
│   └── poteto/            files from poteto
└── scripts/
    ├── figstyle.py        figure style
    ├── check_split.py     finds unsafe splits
    └── review.py          review by another AI tool
```

To change a rule, edit the matching file in `references/`.

## Credits

Parts of this skill come from [poteto/noodle](https://github.com/poteto/noodle) and [poteto/how](https://github.com/poteto/how) by Lauren Tan, under the MIT licence.

| File | Status |
|---|---|
| `poteto/unslop.md` | Unmodified |
| `poteto/principles/` (three files) | Unmodified |
| `poteto/how/`: explorer, explainer and critic prompts, critique rubric | Unmodified |
| `poteto/how/how.md` | Modified: fixed model names removed, file paths changed |
| `reviewer-lenses.md` | Modified: rewritten for research, Architect replaced by Methodologist |
| `review.md`, `orchestration.md` | New text based on ideas from both |

Each copied file has its source link at the top. "Unmodified" means only that note was added.
