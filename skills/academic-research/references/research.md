# Research

## Search

1. Split the question into 3 to 6 separate angles. Choose from:

| Angle | Looks for |
|---|---|
| Core facts | Definitions, primary sources, key numbers |
| Academic | Peer-reviewed papers, benchmarks, theory |
| Critique | Counterarguments, failed replications, limits |
| Recent work | The last one or two years |
| Nearby fields | Ideas the researcher may not have looked for |
| Practice | Code, model cards, technical reports |

2. Always include the critique angle.
3. Search each angle, using the pipeline under "Agents" in `SKILL.md`.
4. Search widely, then report narrowly. Leave out findings that do not change the answer.

For each finding, record the claim, evidence, date, link and grade:

- **A:** peer-reviewed or primary
- **B:** reputable report or preprint
- **C:** blog, opinion or unverified

Prefer the paper over a blog about the paper.

## Confidence tags

Put one after each key claim.

| Tag | Meaning |
|---|---|
| `[Verified]` | Three or more independent sources agree |
| `[Two sources]` | Two independent sources agree |
| `[Single source]` | One source only |
| `[Disputed]` | Sources disagree. Give both sides |

Two papers from the same group, or two articles about one paper, count as one source.

## Triangulate

1. Open the source of each key claim. Confirm that it says what the claim says.
2. Look for a second independent source, and for sources that disagree.
3. Flag numbers older than two years.
4. Remove claims with no source, or mark them `[no source found]`.

## Critique

1. Do the sources lean one way?
2. Which important view is missing?
3. Which conclusion rests only on grade C or single sources?
4. Which claims go further than their evidence?

## Explain a paper

Say what it is before judging it. The reader may be new to it.

**Default (R3):**

- **Claim:** what the authors say, in one sentence.
- **Evidence:** data, models and comparison.
- **Limit:** what the evidence does not show.
- **My use:** how it changes my work, starting with "I".

**Add when useful:**

- **Gotcha:** what a reader would easily get wrong.
- **Open question:** what I could not confirm. Never guess.

**One line (R1),** for a passing citation: *Author et al. (year) show or argue that ...*

Use "show" only when the evidence supports it. Otherwise use "argue" or "report".

Explain first and critique second. This order comes from `poteto/how/how.md`.

## Report format

1. **Answer:** two or three sentences.
2. **Findings by theme,** with links and tags.
3. **Gaps:** what is missing or disputed.
4. **Question recap,** for long reports only: the original request, word for word, then what was covered.
