from atomic_bpe.bpe import merge_pair


def test_merge_pair_replaces_non_overlapping_occurrences_left_to_right():
    assert merge_pair("abab", ("a", "b"), "X") == "XX"
    assert merge_pair("aaa", ("a", "a"), "X") == "Xa"
    assert merge_pair("abc", ("a", "b"), "X") == "Xc"
    assert merge_pair([1, 2, 1, 2, 1], (1, 2), 3) == [3, 3, 1]
    assert merge_pair("", ("a", "b"), "X") == ""
