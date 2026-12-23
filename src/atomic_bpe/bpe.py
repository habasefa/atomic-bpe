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


def merge_pair(sequence, pair, new_symbol):
    """Replace each non-overlapping occurrence of pair with new_symbol."""
    merged = []
    index = 0
    while index < len(sequence):
        if (
            index + 1 < len(sequence)
            and sequence[index] == pair[0]
            and sequence[index + 1] == pair[1]
        ):
            merged.append(new_symbol)
            index += 2
        else:
            merged.append(sequence[index])
            index += 1
    if isinstance(sequence, str):
        return "".join(merged)
    return merged
