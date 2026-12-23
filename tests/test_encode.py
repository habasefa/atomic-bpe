from atomic_bpe.bpe import encode, train


def test_encode_replays_the_learned_merges_in_order():
    vocab, merges = train("aaabdaaabac", 8)
    assert encode("aaabdaaabac", vocab, merges) == [7, 6, 0, 2]
    assert encode("aaab", vocab, merges) == [6]
    assert encode("", vocab, merges) == []
