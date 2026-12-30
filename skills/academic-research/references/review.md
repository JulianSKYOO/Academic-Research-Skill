# Review

The person or model that did the work does not judge it.

## Choose the size

| Work | Reviewers |
|---|---|
| A paragraph or one figure | One: Sceptic |
| A notebook or section | Two: Sceptic and Methodologist |
| A paper, chapter or main result | Three: add Minimalist |

The lenses are in `reviewer-lenses.md`.

## Run it

- **With a terminal:** `python scripts/review.py draft.md --with codex` (or `gemini`, `claude`). Prefer a different AI model from the one that did the work.
- **Without one, such as in the Claude app:** use a fresh subagent. If there is none, start a new chat and paste only the work and one lens.

Ask before sending unpublished work to another provider.

Give the reviewer the work and its intent. Leave out the discussion that produced it.

## What counts as a finding

<!-- Adapted from poteto/how/critic-prompt.md -->

Every finding needs all four:

1. **Severity:** high, medium or low
2. **Problem:** specific, with its place in the text or code
3. **Evidence:** what shows it is a problem
4. **Impact:** what it changes in the conclusion

"Nothing wrong" is a valid review. Do not invent problems.

## Final judgement

<!-- Adapted from poteto/how/how.md -->

Check each finding against the work. Reviewers can be wrong. Then sort them:

- **Act on:** changes a conclusion, or misleads a reader
- **Consider:** real, but the benefit is unclear
- **Noted:** true, but minor
- **Dismissed:** wrong, or a matter of taste. Say why

Show the "act on" list first. Do not change the work until I agree, unless I asked for fixes.
