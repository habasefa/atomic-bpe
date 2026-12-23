import argparse
from pathlib import Path

from .bpe import BASE_VOCAB_SIZE, encode, train


def main(argv=None):
    """Train on a file, print a few merges, and encode one line."""
    parser = argparse.ArgumentParser(
        prog="atomic-bpe",
        description="Train byte-level BPE on a UTF-8 file and encode one line.",
    )
    parser.add_argument("file", type=Path, help="UTF-8 text file to train on")
    parser.add_argument(
        "--vocab-size",
        type=int,
        default=BASE_VOCAB_SIZE + 20,
        help="target vocabulary size (default: %(default)s)",
    )
    parser.add_argument(
        "--show",
        type=int,
        default=5,
        help="number of learned merges to print (default: %(default)s)",
    )
    parser.add_argument(
        "--encode",
        metavar="TEXT",
        default=None,
        help="line to encode (default: first line of the file)",
    )
    args = parser.parse_args(argv)

    try:
        text = args.file.read_text(encoding="utf-8")
    except OSError as error:
        parser.error(f"cannot read {args.file}: {error}")

    try:
        vocab, merges = train(text, args.vocab_size)
    except ValueError as error:
        parser.error(str(error))

    for step, (pair, new_id) in enumerate(merges.items(), start=1):
        if step > args.show:
            break
        print(f"{step}. {pair} -> {new_id} {vocab[new_id]!r}")

    if args.encode is not None:
        line = args.encode
    else:
        lines = text.splitlines()
        line = lines[0] if lines else ""
    print(f"line: {line}")
    print(f"tokens: {encode(line, merges)}")
    return 0
