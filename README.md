# atomic-bpe

Byte-pair encoding, built from first principles, one function at a time.

The first project in the atomic series. By the end you have a working tokenizer whose every line you can defend, because you wrote the line and the check that proves it.

For anyone who has used a tokenizer and wants to know what happens inside. One language and its test runner are the whole prerequisite. No ML background, no GPU.

**Status: stage 8 done.** A byte-level BPE tokenizer and its CLI. `uv run pytest` runs the checks; `uv run atomic-bpe --help` shows the CLI.

## Environment

One install step, one check command. The only prerequisite is [uv](https://docs.astral.sh/uv/); it fetches the Python and pytest it needs.

```bash
uv sync          # create .venv, install pytest from uv.lock
uv run pytest    # run every check
```

`uv sync` installs exactly what `uv.lock` pins, so a clean clone runs the same checks as any other. `.python-version` pins Python 3.12; move it deliberately and re-lock if you do.

Code lives in `src/atomic_bpe/`, checks in `tests/`, tool config in `pyproject.toml`. Nothing else is needed: no GPU, no model weights, no data files.

## CLI

Train on a UTF-8 file, print the first few learned merges, and encode a line:

```bash
uv run atomic-bpe corpus.txt --vocab-size 300 --show 5 --encode "one line"
```

Without `--encode` it encodes the file's first line.

## How this is built

Build one function. Then stop.

One commit per function, with the check that proves it, and nothing else in the same change. The rules that make that explicit — what counts as a finished function, how to pick the next change, what to leave out — live in [AGENTS.md](AGENTS.md), because they bind whoever writes the next commit, not just readers.

## What BPE is, here

Byte-pair encoding compresses a sequence by repeatedly merging the pair that appears most often. Three functions do the work; a fourth calls them in a loop:

1. Count how often each adjacent pair appears.
2. Choose the most frequent pair.
3. Replace that pair everywhere it occurs with one new symbol.
4. Train: repeat 1-3 until the vocabulary reaches the size you asked for.

Each merge mints one new symbol. Starting from 256 bytes, a vocabulary of 260 is four merges. Training is only half a tokenizer: the merges are what you keep. Encoding replays them on new text, and decoding turns the result back into the original text.

A worked example, on characters instead of bytes, ties going to the pair that appears first:

```
aaabdaaabac
aa x4  ->  ZabdZabac
Za x2  ->  YbdYbac
Yb x2  ->  XdXac
Xd x1  ->  WXac
```

Eleven symbols become four. The useful output is the four merge rules, not the short string.

## The road

Stage 0 is setup. Stages 1-4 are the algorithm above. Stages 5-8 turn it into a tokenizer. Nothing past that is scheduled.

- [x] 0. Pick a language. Add one check that fails. Make it pass.
- [x] 1. Count adjacent pairs.
- [x] 2. Choose the most frequent pair.
- [x] 3. Merge that pair everywhere it occurs.
- [x] 4. Train: loop until the vocabulary is the size asked for.
- [x] 5. Encode: text to token ids, applying the learned merges in order.
- [x] 6. Decode: token ids back to the exact text.
- [x] 7. Bytes, not characters, so no input is lost.
- [x] 8. A CLI: train on a file, print a few merges, encode one line.

A stage starts only when the one before it passes its check. A regex prepass, special tokens, save/load, and a faster implementation are not stages yet. They arrive once a stage above them is true and you can say why.

**Done means:** encode then decode returns the input exactly, byte for byte, for text you did not write, including accents and emoji. Not close enough. The same bytes back.

## How to read this repo

The history is the syllabus. Each commit adds one function and its check, and its message says why that step belongs in the algorithm. Oldest first:

```bash
git log --reverse --oneline
```

Working through it yourself? Take the next unchecked stage, write the check first, and don't open a later commit until it passes. Your derivation is the point.

## Checks

One check per function, named after the claim it makes. A check is a claim, not a demo:

```
count_pairs("aba")                  ->  {("a", "b"): 1, ("b", "a"): 1}
merge_pair("abab", ("a", "b"), "X") ->  "XX"
```

The commands are in [Environment](#environment). They must work from a clean clone.

## What this repo will not do yet

- Wrap an existing tokenizer and call that the work.
- Train a model. That is atomic-llm.
- Add a function because a full tokenizer usually has it.
- Optimize before the slow version is understood.

## References

Why BPE, then the smallest complete implementation, then the one you check against. Compare with these at the end; don't start from them.

- Sennrich, Haddow, and Birch, [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909) (2016). Where BPE enters NLP.
- Radford et al., [Language Models are Unsupervised Multitask Learners](https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (2019). GPT-2 and byte-level BPE.
- Karpathy, [minbpe](https://github.com/karpathy/minbpe). The smallest complete implementation, with exercises.
- OpenAI, [tiktoken](https://github.com/openai/tiktoken). A production tokenizer to compare against.

## Series

Each repo answers one question and stops.

| Repo | Scope |
| --- | --- |
| atomic-bpe | BPE tokenizer from scratch |
| atomic-llm | GPT, LLaMA, RoPE, GQA and MoE |
| atomic-train | Pretraining, scaling and distributed training |
| atomic-lora | Parameter-efficient fine-tuning |
| atomic-rl | RLHF, PPO, DPO and GRPO |
| atomic-attention | FlashAttention and optimized attention kernels |
| atomic-quant | GPTQ and low-precision computation |
| atomic-infer | PagedAttention, continuous batching, prefix caching and speculative decoding |
| atomic-serve | Distributed inference, scheduling and prefill/decode disaggregation |

Later projects sit on what this one makes obvious. They are separate repos. This one does not try to become them. Shared ideas get re-derived in the repo that needs them; pull a piece out for reuse only after both sides are clear.
