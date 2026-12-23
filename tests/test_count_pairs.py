from atomic_bpe.bpe import count_pairs


def test_count_pairs_counts_every_adjacent_pair():
    assert count_pairs("aba") == {("a", "b"): 1, ("b", "a"): 1}
    assert count_pairs("aaa") == {("a", "a"): 2}
    assert count_pairs("abab") == {("a", "b"): 2, ("b", "a"): 1}
    assert count_pairs("a") == {}
    assert count_pairs("") == {}
