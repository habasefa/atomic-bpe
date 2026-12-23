"""Byte-pair encoding, built from first principles, one function at a time."""


def count_pairs(sequence):
    """Count every adjacent pair in a sequence."""
    counts = {}
    for left, right in zip(sequence, sequence[1:]):
        pair = (left, right)
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def choose_best_pair(pair_counts):
    """Choose the most frequent pair, breaking ties by first appearance."""
    best_pair = None
    best_count = -1
    for pair, count in pair_counts.items():
        if count > best_count:
            best_pair = pair
            best_count = count
    return best_pair
