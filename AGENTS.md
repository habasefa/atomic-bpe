# AGENTS.md

Atomic is a research-oriented series of ML and ML systems projects. The README defines what each repository investigates; this file defines how to work on it.

The objective is scientific understanding through implementation, experimentation, and measurement. These are research artifacts, not tutorials or production applications.

## 1. The Rule

**Build one function. Then stop.**

A change is complete when:

- The mathematical or algorithmic justification is understood.
- The simplest correct implementation exists.
- A meaningful correctness check passes.
- All previous checks still pass.
- Nothing unrelated was introduced.

Apply the same discipline to experiments and benchmarks. One logical change per commit. State what comes next, but do not implement it.

## 2. Implementation

- Start from primary literature and derive the mathematics.
- Implement core algorithms from scratch using PyTorch or lower-level tools where appropriate.
- Use existing implementations as correctness and performance references.
- Verify outputs, gradients, numerical stability, and mathematical invariants.
- Prefer explicit tensor operations and readable mathematical implementations.
- Establish correctness before optimization.
- Avoid premature abstractions, unnecessary dependencies, frameworks, and production infrastructure.
- Respect repository scope and non-goals.

## 3. Experimental Rigor

- Define the research question, hypothesis, baseline, variables, and evaluation protocol.
- Conduct controlled experiments, ablations, and sensitivity analyses.
- Match parameter counts, token budgets, FLOPs, or wall-clock time according to the research question.
- Maintain independent training, validation, and test sets.
- Run multiple seeds where feasible and report uncertainty.
- Investigate unexpected and negative results.
- Never silently change experimental conditions or cherry-pick results.

## 4. Evaluation and Benchmarking

Select metrics relevant to the research question.

| Area | Metrics |
| --- | --- |
| Tokenization | Compression, bytes/token, throughput, memory |
| Language modeling | Cross-entropy loss, perplexity, bits/byte, generalization gap |
| Training | Tokens/s, convergence, FLOPs, MFU, peak memory, compute to target loss |
| Inference | TTFT, TPOT, prefill/decode throughput, P50/P95/P99 latency, KV-cache memory |
| GPU kernels | Latency, bandwidth, arithmetic intensity, occupancy, numerical error |
| Distributed systems | Communication cost, scaling efficiency, computation/communication overlap |
| Post-training | Reward, win rate, KL divergence, task performance, training stability |

Perplexity comparisons require equivalent tokenization and evaluation protocols. Use bits per byte when comparing different tokenizers on identical held-out text.

For performance benchmarks:

- Use meaningful baselines and representative workloads.
- Warm up and account for asynchronous GPU execution.
- Separate compilation, initialization, and steady-state costs.
- Report repetitions, variability, hardware, precision, and software versions.
- Verify numerical equivalence before claiming speedups.

## 5. Computational Analysis

Derive and measure relevant computational costs:

- Parameter count and FLOPs.
- Activation, gradient, optimizer, and KV-cache memory.
- Memory traffic and arithmetic intensity.
- Communication volume and theoretical performance bounds.

Use PyTorch Profiler, Nsight Systems, and Nsight Compute where appropriate.

Identify whether workloads are compute-, memory-, communication-, or overhead-bound. Optimize measured bottlenecks, not assumed ones.

The initial hardware is a GTX 1650 with 4 GB VRAM. Design feasible pilot experiments and document hardware limitations. Do not extrapolate unsupported conclusions.

## 6. Reproducibility and Results

Every empirical result must be traceable to:

- Code revision and experiment configuration.
- Dataset, preprocessing, tokenizer, and model configuration.
- Hyperparameters, seeds, hardware, and software versions.
- Raw measurements and reproduction commands.

Generate publication-quality figures from recorded data: learning curves, loss versus tokens/FLOPs/time, scaling laws, ablations, throughput, latency, memory consumption, and roofline analysis where applicable.

Explain why results occur, not merely what the figures show.

Distinguish theoretical estimates, hypotheses, and measured results. Never fabricate data, citations, or conclusions.

## 7. Documentation

The README should contain the research questions, references, mathematical foundations, scope, principal findings, and reproduction instructions.

Maintain a technical research report covering methodology, baselines, experiments, quantitative results, interpretation, and limitations.

Create experiment, benchmark, analysis, and result directories only when needed. Do not build infrastructure speculatively.

Write for ML researchers and systems engineers. No tutorial filler, marketing language, or unsupported claims of novelty.

## 8. Definition of Done

Working code is not sufficient.

A research project is complete when its questions have been addressed through:

- Mathematically justified implementations.
- Correctness and numerical verification.
- Meaningful baselines and controlled experiments.
- Quantitative evaluation and performance analysis.
- Reproducible measurements, figures, and conclusions.
- Explicit limitations and negative results.

After each change, report what was done, why, what was verified or measured, and what comes next.

**Understand. Implement. Verify. Measure. Explain.**