# atomic-bpe

The first project in the atomic series. Byte-pair encoding, built from first principles, one function at a time.

Later projects, starting with atomic-llm, sit on what this one makes obvious: how text becomes tokens. They are separate repos. This one does not try to become them.

## The rule

Build one function. Then stop.

A function is in when:

1. Its name says the one thing it does.
2. You can say, in a sentence, why that step exists in the algorithm. Derived here, not hidden inside a library.
3. A small check fails if the function is wrong.
4. Nothing else landed in the same change.

If the next thought is a second function, that is the next change. Start with the simplest version that is still the real algorithm. Add speed, files, or edge cases only when you can point at the reason.

## What BPE is, here

Byte-pair encoding compresses a sequence by repeatedly merging the pair that shows up most often.

The algorithm is four steps. Each step is a function, and each function waits its turn:

1. Count how often each adjacent pair appears.
2. Choose the most frequent pair.
3. Merge that pair everywhere it occurs.
4. Repeat until the vocabulary is the size you asked for.

A command-line tool, special tokens, and Unicode edge cases come after those four exist and the checks pass. A faster implementation comes after the slow one is understood.

## What this repo will not do yet

- Wrap an existing tokenizer and call that the work.
- Train a model. That is atomic-llm.
- Add a function because a full tokenizer usually has it.

## Series

| Repo | Question it answers |
| --- | --- |
| atomic-bpe | How does text become tokens? |
| atomic-llm | How does a small language model train and run on those tokens? |

Shared ideas get re-derived in the repo that needs them. Pull a piece out for reuse only after both sides are already clear.
