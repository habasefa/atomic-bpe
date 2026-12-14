# AGENTS.md

Rules for every repo in the atomic series. The repo's [README.md](README.md) says what that repo is and why it exists; this file says how to work on it. Both bind.

## The rule

Build one function. Then stop.

A function is in when:

1. Its name says the one thing it does.
2. You can say, in a sentence, why that step exists in the algorithm. Derived here, not hidden inside a library.
3. A small check fails if the function is wrong.
4. Nothing else landed in the same change.

If the next thought is a second function, that is the next change. Do the first, stop, and say what the second is. Start with the simplest version that is still the real algorithm.

## The series

Each repo answers one question and stops. Later ones build on what earlier ones make obvious; they do not share code by default.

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

Shared ideas get re-derived in the repo that needs them. Pull a piece out for reuse only after both sides are already clear.

## Choosing the next change

The road in the repo's README is the queue. Take the lowest unchecked stage.

- If there is no road yet, adding one is the first change.
- Stage 0 of a new repo: choose a language, add a check that fails, make it pass.
- A stage starts only when the one before it passes its check.
- If a stage turns out to be two functions, split the stage in the README. Do not do both in one change.
- Asked for work outside the current stage? Name the stage or the non-goal it belongs to and leave it out of this change.

## Staying in scope

Work only on the question this repo answers. The table above says where each question belongs.

- If a task belongs to another repo, name that repo and stop. A tokenizer change does not become a training script.
- Do not import code from a sibling repo. Compare against it, do not depend on it.
- Do not build the next repo's feature here because it would be convenient. There is a repo for it.

## Order of work

1. Write the check first. It must fail for the right reason.
2. Write the function until it passes.
3. Run every check. Nothing that passed before may fail.
4. Commit once: one function, one message, and the stage's checkbox if it is now true.

## Commit messages

State the stage, the function, and the reason the step exists:

```
stage 1: <function> — <why this step is in the algorithm>
```

For example, in atomic-bpe:

```
stage 1: count adjacent pairs — the merge is whichever pair appears most often
```

## Do not

- Skip a stage, or land two functions in one change.
- Add a library that does the algorithm for you.
- Add a CLI, a faster path, or an edge case before the stage that asks for it.
- Optimize or generalize before the slow version is correct.
- Touch files the change does not need.

The non-goals in the repo's README are binding as well: whatever that repo says it will not do yet, it does not do yet.

## End state

Each repo's README holds its definition of done. Work toward it; do not claim it before it holds.
