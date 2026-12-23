from atomic_bpe.bpe import decode, encode, train


def test_decode_turns_token_ids_back_into_the_exact_text():
    vocab, merges = train("aaabdaaabac", 8)
    assert decode([7, 6, 0, 2], vocab) == "aaabdaaabac"
    assert decode([4], vocab) == "aa"
    assert decode(encode("aaab", vocab, merges), vocab) == "aaab"
    assert decode([], vocab) == ""
