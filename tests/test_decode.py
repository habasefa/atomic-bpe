from atomic_bpe.bpe import BASE_VOCAB_SIZE, decode, encode, train


def test_decode_turns_token_ids_back_into_the_exact_text():
    vocab, merges = train("aaabdaaabac", BASE_VOCAB_SIZE + 4)
    assert decode([259, 258, 97, 99], vocab) == "aaabdaaabac"
    assert decode([256], vocab) == "aa"
    assert decode(encode("aaab", merges), vocab) == "aaab"
    assert decode([], vocab) == ""
