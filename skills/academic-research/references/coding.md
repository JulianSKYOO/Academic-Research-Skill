# Coding

Readers should be able to copy a cell, change a setting and run it.

## Rules

1. **Each notebook works alone.** Settings go at the top.
2. **Functions take what they need as inputs.** No hidden globals.
3. **Explicit over clever.** Short functions with clear names. No helper "just in case".
4. **Load data from a link or a relative path.** Never from a personal folder.
5. **PyTorch** for new models, unless the project already uses another library.
6. **Do not hide warnings.** Fix them, or silence one by name and say why.
7. **Write `.ipynb`, `.py` or `.md`.** Make a PDF only when asked.

## Comments (style C4)

Each kind of comment has one place:

| Comment | Where |
|---|---|
| The question | Markdown heading above the cell |
| The purpose | One-line docstring |
| A warning or hidden assumption | Beside the line |

Do not describe what the code already shows. In `.py` files, which have no headings, say why each block exists.

### Example

> ### Why split by year?
> A random split would let the model learn from years after the ones it predicts.

```python
TEST_YEARS = 9  # same test period as every other experiment


def split_by_year(df, test_years=TEST_YEARS):
    """Hold out the latest years of each country."""
    test = df.groupby('country').tail(test_years)  # relies on df being sorted by year
    train = df.drop(test.index)
    return train, test
```

## Notebook order

1. Title as a question, with the answer in one or two sentences
2. Setup and settings
3. One question per section
4. Results: one table or figure, with its finding stated above it

Run it from top to bottom in a fresh kernel before sharing it.
