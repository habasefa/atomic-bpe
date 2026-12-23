from atomic_bpe.bpe import train


def test_train_merges_until_the_vocabulary_reaches_the_requested_size():
    vocab, merges = train("aaabdaaabac", 8)
    assert vocab == {
        0: "a",
        1: "b",
        2: "c",
        3: "d",
        4: "aa",
        5: "aaa",
        6: "aaab",
        7: "aaabd",
    }
    assert merges == {(0, 0): 4, (4, 0): 5, (5, 1): 6, (6, 3): 7}
    assert list(merges) == [(0, 0), (4, 0), (5, 1), (6, 3)]

    vocab, merges = train("aaa", 10)
    assert len(vocab) == 3
    assert list(merges.items()) == [((0, 0), 1), ((1, 0), 2)]

    vocab, merges = train("aba", 2)
    assert vocab == {0: "a", 1: "b"}
    assert merges == {}
