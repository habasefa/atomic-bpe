from atomic_bpe.bpe import BASE_VOCAB_SIZE, encode, train


def test_encode_replays_the_learned_merges_in_order():
    vocab, merges = train("aaabdaaabac", BASE_VOCAB_SIZE + 4)
    assert encode("aaabdaaabac", merges) == [259, 258, 97, 99]
    assert encode("aaab", merges) == [258]
    assert encode("", merges) == []
