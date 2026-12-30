"""Stop an experiment when the training and validation split is unsafe.

In a notebook:
    from check_split import check_split
    check_split(train, val, keys=['country', 'year'], group='country', time='year')

In a terminal:
    python check_split.py train.csv val.csv --keys country year --group country --time year
"""
import argparse
import sys

import pandas as pd


def find_split_problems(train, val, keys, group=None, time=None):
    """List every problem found. An empty list means the split passed."""
    problems = []

    # Tuning on rows the model has seen makes scores look better than they are
    shared = train[keys].drop_duplicates().merge(val[keys].drop_duplicates(), on=keys)
    if len(shared):
        problems.append(f'{len(shared)} rows are in both training and validation')

    # A "last 10%" split on stacked data keeps only the last group
    if group:
        missing = sorted(set(train[group]) - set(val[group]), key=str)
        if missing:
            problems.append(f'validation has no rows for: {", ".join(map(str, missing))}')

    # Validating on the past lets the model use the future
    if time:
        pairs = [('all data', train, val)]
        if group:
            pairs = [(name, train[train[group] == name], rows) for name, rows in val.groupby(group)]
        for name, before, after in pairs:
            if len(before) and after[time].min() <= before[time].max():
                problems.append(f'{name}: validation starts at {after[time].min()}, '
                                f'but training runs to {before[time].max()}')
    return problems


def check_split(train, val, keys, group=None, time=None):
    """Raise an error if the split is unsafe, otherwise print a short summary."""
    problems = find_split_problems(train, val, keys, group, time)
    if problems:
        raise ValueError('Unsafe split:\n- ' + '\n- '.join(problems))
    print(f'Split passed: {len(train)} training rows, {len(val)} validation rows')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Check a training and validation split.')
    parser.add_argument('train')
    parser.add_argument('val')
    parser.add_argument('--keys', nargs='+', required=True, help='columns that identify one row')
    parser.add_argument('--group', help='column such as country or subject')
    parser.add_argument('--time', help='column such as year or date')
    args = parser.parse_args()
    try:
        check_split(pd.read_csv(args.train), pd.read_csv(args.val), args.keys, args.group, args.time)
    except (ValueError, KeyError) as error:
        sys.exit(str(error))
