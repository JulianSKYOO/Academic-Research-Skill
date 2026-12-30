# Experiments

## Plan first

Write `notes/plan.md` with these headings. Keep it to one page.

- **Question:** one sentence.
- **Would prove me wrong:** the result that rejects the idea.
- **Data:** source, version, size.
- **Split:** how train, validation and test are separated, and why.
- **Baseline:** the simplest method that could work.
- **Metric:** one main metric.
- **Steps:** small, each with a check.

For an important choice, sketch two or three options before choosing. See `poteto/principles/exhaust-the-design-space.md`.

## Before trusting a result

1. **Split.** Run `scripts/check_split.py`. It stops when:
   - a row is in both training and validation
   - a group, such as a country or subject, is missing from validation
   - validation contains earlier dates than training
2. **Stacked data.** Never use a "last 10%" split on data stacked by group. It takes only the last group.
3. **Baseline.** Report it in the same table, on the same rows.
4. **Tuning.** Remove validation rows from training. Use the test set once.
5. **Variation.** Report more than one run when results change between runs.
6. **LLMs.** Record the exact model version, prompt, sampling settings and date. Check whether test data may be in the training data.
7. **Metrics.** If a result looks sudden, try a smoother metric before calling it a jump.

## When something fails

Find the cause before fixing it. Change one thing at a time. After two failed attempts at the same fix, stop and report what is known.
