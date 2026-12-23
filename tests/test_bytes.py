from atomic_bpe.bpe import BASE_VOCAB_SIZE, decode, encode, train


def test_encode_decode_round_trips_unseen_utf8_text_byte_for_byte():
    vocab, merges = train("aaabdaaabac", BASE_VOCAB_SIZE + 4)
    text = "héllo 🌍 世界 — cañón"
    token_ids = encode(text, merges)
    decoded = decode(token_ids, vocab)
    assert decoded == text
    assert decoded.encode("utf-8") == text.encode("utf-8")
