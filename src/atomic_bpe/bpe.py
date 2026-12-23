"""Byte-pair encoding, built from first principles, one function at a time."""


def count_pairs(sequence):
    """Count every adjacent pair in a sequence."""
    counts = {}
    for left, right in zip(sequence, sequence[1:]):
        pair = (left, right)
        counts[pair] = counts.get(pair, 0) + 1
    return counts
