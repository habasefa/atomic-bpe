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


def train(text, vocab_size):
    """Learn merges until the vocabulary reaches vocab_size."""
    alphabet = sorted(set(text))
    vocab = {index: character for index, character in enumerate(alphabet)}
    token_to_id = {character: index for index, character in enumerate(alphabet)}
    tokens = [token_to_id[character] for character in text]
    merges = {}
    next_id = len(vocab)
    while len(vocab) < vocab_size:
        pair_counts = count_pairs(tokens)
        if not pair_counts:
            break
        pair = choose_best_pair(pair_counts)
        tokens = merge_pair(tokens, pair, next_id)
        vocab[next_id] = vocab[pair[0]] + vocab[pair[1]]
        merges[pair] = next_id
        next_id += 1
    return vocab, merges


def encode(text, vocab, merges):
    """Encode text into token ids by replaying the learned merges in order."""
    token_to_id = {
        piece: token_id
        for token_id, piece in vocab.items()
        if len(piece) == 1
    }
    tokens = [token_to_id[character] for character in text]
    for pair, new_id in merges.items():
        tokens = merge_pair(tokens, pair, new_id)
    return tokens


def decode(token_ids, vocab):
    """Turn token ids back into text."""
    return "".join(vocab[token_id] for token_id in token_ids)
