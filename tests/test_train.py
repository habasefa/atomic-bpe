import pytest

from atomic_bpe.bpe import BASE_VOCAB_SIZE, train


def test_train_merges_until_the_vocabulary_reaches_the_requested_size():
    vocab, merges = train("aaabdaaabac", BASE_VOCAB_SIZE + 4)
    assert len(vocab) == BASE_VOCAB_SIZE + 4
    assert vocab[ord("a")] == b"a"
    assert vocab[256] == b"aa"
    assert vocab[257] == b"aaa"
    assert vocab[258] == b"aaab"
    assert vocab[259] == b"aaabd"
    assert list(merges.items()) == [
        ((ord("a"), ord("a")), 256),
        ((256, ord("a")), 257),
        ((257, ord("b")), 258),
        ((258, ord("d")), 259),
    ]

    vocab, merges = train("aaa", BASE_VOCAB_SIZE + 10)
    assert len(vocab) == BASE_VOCAB_SIZE + 2
    assert list(merges.items()) == [
        ((ord("a"), ord("a")), 256),
        ((256, ord("a")), 257),
    ]

    vocab, merges = train("aba", BASE_VOCAB_SIZE)
    assert len(vocab) == BASE_VOCAB_SIZE
    assert merges == {}

    with pytest.raises(ValueError):
        train("aba", BASE_VOCAB_SIZE - 1)
