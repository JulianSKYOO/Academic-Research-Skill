---
name: academic-research
description: Professional academic research in machine learning, neural networks and LLMs with Python. Use for literature search, explaining or critiquing papers, planning and checking experiments, research notebooks, figures, and academic writing in British English.
---

# Academic research

For professional academic work in machine learning, deep learning and LLMs. The reader is a researcher in the field.

Put the finding first, then the reason. Keep it short. One good insight beats five obvious ones.

## Pick the task

Read only the files the task needs.

| Task | Read |
|---|---|
| Find or compare literature | `references/research.md` |
| Explain or summarise a paper | `references/research.md`, "Explain a paper" |
| Plan or run an experiment | `references/experiments.md` |
| Write or tidy Python and notebooks | `references/coding.md` |
| Make a figure | `references/figures.md` |
| Write or edit text | `references/writing.md` |
| Review a draft, result or notebook | `references/review.md` |
| Use several agents | "Agents" below, then `references/orchestration.md` |
| Explain how a codebase works | `references/poteto/how/how.md` |

A small request gets one step, not the full sequence.

## Full sequence

For a whole project, work in this order. Save each result to a file, so the next step reads the file and not the chat.

1. **Question.** State it in one sentence, with what would prove it wrong.
2. **Plan.** Write `notes/plan.md`: scope, data, baseline, metric, steps. **Stop for approval.**
3. **Research.** Run the agent pipeline below. Write `notes/findings.md`, with a source for every claim.
4. **Experiment.** Notebook or script, with a simple baseline first.
5. **Check.** Run `scripts/check_split.py` and open every figure.
6. **Review.** Use a reviewer that did not do the work. Write to `reviews/`.
7. **Write.** Results, captions and related work.
8. **Save lessons.** Add to `notes/lessons.md` only if the lesson passes the test below.

Finish one question before starting another.

## Agents

Use this pipeline for literature searches and other questions with several sides. For one paper, one figure or a quick fact, work alone.

```
[1 Decompose]    lead          question -> 3 to 6 separate angles
       |
[2 Research]     in parallel   one agent per angle, read-only
       |
[3 Merge]        lead          join findings, remove repeats, list conflicts
       |
[4 Triangulate]  one agent     open the sources, confirm claims, fill gaps
       |
[5 Critique]     new agent     look for bias, weak evidence, missing views
       |
[6 Synthesise]   lead          answer first, with tags beside the claims
```

1. **Decompose.** Pick angles from `references/research.md`. Always include a critique angle. If one angle needs another's result, run them in order.
2. **Research.** Start one agent per angle, all at once, up to six. Give each one the brief below.
3. **Merge.** Two agents citing the same paper is one source, not two.
4. **Triangulate.** This agent asks: *is each claim what the source says?* It opens the source of every key claim, looks for a second independent one, and searches again only to fill gaps.
5. **Critique.** This agent asks: *is the overall picture fair?* Give it the checked findings and a neutral one-line topic. Leave out the original request and any hoped-for answer, to limit confirmation bias. It may reply "nothing wrong".
6. **Synthesise.** Put the results of steps 4 and 5 into the text as tags. Remove claims that failed. Do not add a separate critique section.

**Smaller questions:** with two angles or fewer, the lead does steps 1 to 4 and one agent does step 5.

**If agents are not available:** do the same steps in order. For step 5, reread only the findings, or ask for a new chat.

### Brief for each research agent

```
Topic: <one sentence>
Your angle: <angle>. Other agents cover: <other angles>.
Search: at least 3 different searches. Prefer primary sources.
Record for each finding: claim, evidence, date, full link, grade.
Grade: A peer-reviewed or primary, B reputable report or preprint, C blog or opinion.
If there is no link, write [no source found]. Never guess.
Return: a markdown list, strongest finding first. Do not edit any files.
```

Rules for other kinds of work, such as coding and review, are in `references/orchestration.md`.

## Always

- **Check the real thing.** "It ran" is not proof. Read the numbers, open the figure, run the notebook from top to bottom.
- **Compare with a simple baseline.** A model that cannot beat it adds nothing. Use the same rows for both.
- **Never invent** a source, number, quotation or result. Say what is unknown.
- **Label data honestly.** Mark simulated or illustrative data inside the figure itself.
- **Say what was not checked.**

## Stop and ask before

- changing the research question, hypothesis, metric, dataset or test set
- dropping data or a result that does not fit
- sending unpublished work to another AI provider
- anything that costs money or cannot be undone

For everything else, make a sensible choice, say which, and continue.

## Lessons

At the start of a project, read `notes/lessons.md` if it exists.

Save a lesson only if it is needed often, or costly to get wrong. If the same lesson appears twice, turn it into a check or script and delete the note. See `references/poteto/principles/encode-lessons-in-structure.md`.

## Credits

Files in `references/poteto/` come from Lauren Tan (poteto), MIT licence. Each one says whether it was modified. See `LICENSE-poteto.txt`.
