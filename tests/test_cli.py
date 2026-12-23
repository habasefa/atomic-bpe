import pytest

from atomic_bpe.cli import main


def test_cli_trains_prints_merges_and_encodes_a_line(tmp_path, capsys):
    corpus = tmp_path / "corpus.txt"
    corpus.write_text("aaabdaaabac\n", encoding="utf-8")

    assert (
        main(
            [
                str(corpus),
                "--vocab-size",
                "260",
                "--show",
                "2",
                "--encode",
                "aaab",
            ]
        )
        == 0
    )
    output = capsys.readouterr().out
    assert "1. (97, 97) -> 256 b'aa'" in output
    assert "2. (256, 97) -> 257 b'aaa'" in output
    assert "3." not in output
    assert "line: aaab" in output
    assert "tokens: [258]" in output

    assert main([str(corpus), "--vocab-size", "260"]) == 0
    output = capsys.readouterr().out
    assert "line: aaabdaaabac" in output
    assert "tokens: [259, 258, 97, 99]" in output

    with pytest.raises(SystemExit):
        main([str(corpus), "--vocab-size", "10"])
