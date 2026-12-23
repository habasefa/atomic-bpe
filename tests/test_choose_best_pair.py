from atomic_bpe.bpe import choose_best_pair, count_pairs


def test_choose_best_pair_picks_most_frequent_and_breaks_ties_by_first_appearance():
    assert choose_best_pair({("a", "b"): 3, ("b", "c"): 2}) == ("a", "b")
    assert choose_best_pair({("a", "b"): 1, ("b", "c"): 4, ("c", "a"): 4}) == ("b", "c")
    assert choose_best_pair({("a", "b"): 2, ("b", "a"): 2}) == ("a", "b")
    assert choose_best_pair(count_pairs("abac")) == ("a", "b")
    assert choose_best_pair({}) is None
