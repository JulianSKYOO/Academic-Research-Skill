<!--
Modified from poteto's code.
Source: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/adversarial-review/references/reviewer-lenses.md
Changes: questions rewritten for research. "Architect" replaced by "Methodologist".
Licence: MIT, Copyright (c) 2026 Lauren Tan. See LICENSE-poteto.txt.
-->

# Reviewer lenses

Each reviewer uses one lens only.

## Sceptic

Challenge whether it is true. Ask:

- Which claims go further than the evidence?
- What else could explain this result?
- Which numbers, sources or quotations cannot be traced?
- What does the author believe that is not shown?
- Which result would disappear with another seed, dataset or metric?

## Methodologist

Challenge whether the test is fair. Ask:

- Does any information leak from validation or test into training?
- Is there a simple baseline, scored on the same rows?
- Does the metric measure what the claim is about?
- Were all methods tuned with equal effort?
- Are the sample, number of runs and uncertainty reported?

## Minimalist

Challenge whether it is needed. Ask:

- What can be cut without losing the main point?
- Which figure, table or experiment does not support a claim?
- Where would a simpler method or sentence do the same job?
- Which parts would a busy reader skip?
