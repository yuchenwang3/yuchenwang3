## Yuchen (Ean) Wang

I'm a CS master's student at UIUC and a research intern on Alibaba's Accio team. I work on post-training for
tool-using agents, and on the environments, graders and training infrastructure that go with it.
Before UIUC I studied AI at Peking University (Zhi Class).

[Website](https://yuchenwang3.github.io/) · [Scholar](https://scholar.google.com/citations?user=NharhG8AAAAJ) · [LinkedIn](https://www.linkedin.com/in/yuchen3) · [Email](mailto:yuchenwang0303@gmail.com) · [WeChat](https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/main/assets/wechat-qr.jpg)

### Research

- **[Occamy-1.0](https://accio-lab.github.io/occamy/)** (core contributor). A 35B-A3B agent model for long-horizon tool use.
  I worked on the post-training recipe, async RL infrastructure and task/grader generation.
  AutomationBench strict pass rate went from 7.5% to 27.6% over the base model; 1.5M+ downloads on Hugging Face, counting official and community quantizations.
  [report](https://arxiv.org/abs/2609.11977) · [model](https://huggingface.co/Accio-Lab/Occamy-1.0) · [code](https://github.com/Accio-Lab/occamy)
- **[CUAnything](https://arxiv.org/abs/2612.02927)** (first author). Turns API-based workflow benchmarks into GUI environments
  for computer-use agents. On the same 600 AutomationBench tasks, DeepSeek V4.1 Flash solves 56% through the API and 9% through the GUI.
- **[RareDx](https://arxiv.org/abs/2609.35549)** (co-first author). Graph-grounded RL for rare-disease diagnosis.
- **CineFlow** (co-first author). Runs independent scenes of a video in parallel; 1.7–5.5× faster end to end on 8 H100s.
- Smaller projects: [adaptive prompt packing](https://yuchenwang3.github.io/assets/pdf/projects/dynamic-prefill-online-packing-report.pdf),
  [GPT-2 CUDA kernels](https://yuchenwang3.github.io/assets/pdf/projects/gpt2-processing-unit-report.pdf),
  [RL for legal reasoning](https://yuchenwang3.github.io/assets/pdf/projects/legal-reasoning-thesis.pdf) (undergrad thesis).

### Open source

<!-- PR-PREVIEWS:START -->

16 merged PRs across 12 projects so far. A few I'd point to:

- [vLLM #54699](https://github.com/vllm-project/vllm/pull/54699): convert BF16 MoE weights in place, halving peak memory while loading (7.88 → 3.94 GiB)
- [FlashInfer #4984](https://github.com/flashinfer-ai/flashinfer/pull/4984): FP8 KV prefill was silently dropping the K/V scales; put them back
- [Megatron-LM #7864](https://github.com/NVIDIA/Megatron-LM/pull/7864): keep Adam's step counter when restoring a distributed checkpoint
- [NeMo RL #4193](https://github.com/NVIDIA-NeMo/RL/pull/4193): eval prompts were rendered piecemeal (duplicate system/start tokens); render the whole conversation once
- [HF Datasets #8670](https://github.com/huggingface/datasets/pull/8670): keep source shards through a streaming shuffle so DataLoader workers can still split the work (4 workers over 19 shards)
- [mcore-bridge #211](https://github.com/modelscope/mcore-bridge/pull/211): score packed QSA per document instead of across the whole pack (2.7× faster selector)

<details>
<summary>Other merged PRs</summary>

- [NeMo RL #4176](https://github.com/NVIDIA-NeMo/RL/pull/4176): Unify worker selection through configuration
- [NeMo Gym #2726](https://github.com/NVIDIA-NeMo/Gym/pull/2726): Preserve HTTP errors across process boundaries (co-author)
- [Megatron Bridge #6312](https://github.com/NVIDIA-NeMo/Megatron-Bridge/pull/6312): Make HF/Megatron comparison failures return a nonzero exit status
- [ms-swift #9591](https://github.com/modelscope/ms-swift/pull/9591): Expose Muon coefficient selection
- [ms-swift #9598](https://github.com/modelscope/ms-swift/pull/9598): Add order-preserving packing
- [ms-swift #9599](https://github.com/modelscope/ms-swift/pull/9599): Pass through Muon Nesterov settings
- [ms-swift #9602](https://github.com/modelscope/ms-swift/pull/9602): Warm up NCCL before training
- [vime #337](https://github.com/vllm-project/vime/pull/337): Forward recompute flags; fix hybrid models
- [Emerging Optimizers #230](https://github.com/NVIDIA-NeMo/Emerging-Optimizers/pull/230): Keep Muon scale-invariant
- [FlashAttention #2507](https://github.com/Dao-AILab/flash-attention/pull/2507): Prevent redundant backward-kernel recompilation with stable cache keys, without CPU–GPU sync ([my fix was adopted by the PR author](https://github.com/Dao-AILab/flash-attention/pull/2507#issuecomment-4921776396))
- [vLLM #58219](https://github.com/vllm-project/vllm/pull/58219): Clarify Qwen3 parser boundary tokens in custom grammars

</details>

<details>
<summary>In review (24)</summary>

- [Terminal-Bench-Science #2841](https://github.com/harbor-framework/terminal-bench-science/pull/2841): Task: voice perturbation analysis, graded on 136 withheld recordings
- [Terminal-Bench-Science #2843](https://github.com/harbor-framework/terminal-bench-science/pull/2843): Task: red-giant asteroseismology, graded on 70 withheld light curves
- [Terminal-Bench-Science #2864](https://github.com/harbor-framework/terminal-bench-science/pull/2864): Task: GNSS station velocities with paired accuracy and uncertainty gates
- [Terminal-Bench-Science #2866](https://github.com/harbor-framework/terminal-bench-science/pull/2866): Task: cortical layer analysis on sections from an unseen donor
- [Terminal-Bench-Science #3140](https://github.com/harbor-framework/terminal-bench-science/pull/3140): Task: palaeomagnetic remanence directions, graded on 45 withheld sites
- [NeMo RL #3943](https://github.com/NVIDIA-NeMo/RL/pull/3943): Bypass driver tensor materialization in distillation; 4.4–5.3× faster transfers in a controlled Ray benchmark
- [mcore-bridge #212](https://github.com/modelscope/mcore-bridge/pull/212): Preserve low-precision rounding in gated residual mixing
- [mcore-bridge #213](https://github.com/modelscope/mcore-bridge/pull/213): Bound PLE backward's extra workspace through chunked token reductions
- [slime #2412](https://github.com/THUDM/slime/pull/2412): Score fan-out rollout samples as a flat group
- [vLLM #68261](https://github.com/vllm-project/vllm/pull/68261): Clamp non-finite prompt and output logprobs across serving endpoints to prevent JSON serialization failures
- [Megatron-LM #5395](https://github.com/NVIDIA/Megatron-LM/pull/5395): Skip gradient clipping for Muon
- [Megatron-LM #5396](https://github.com/NVIDIA/Megatron-LM/pull/5396): Fuse GDN Q/K normalization to remove an extra backward activation buffer
- [Megatron-LM #5400](https://github.com/NVIDIA/Megatron-LM/pull/5400): Route GDN input projections to Adam
- [Megatron-LM #5431](https://github.com/NVIDIA/Megatron-LM/pull/5431): Exclude GDN input projections from global clipping
- [Megatron-LM #5463](https://github.com/NVIDIA/Megatron-LM/pull/5463): Enable selective Mamba mixer recompute to save activation memory without full-layer recomputation
- [Megatron-LM #7881](https://github.com/NVIDIA/Megatron-LM/pull/7881): Reuse packed chunkwise CP metadata across GDN and KDA layers
- [SGLang #38063](https://github.com/sgl-project/sglang/pull/38063): Explain cold MXFP4 JIT startup
- [SGLang #39765](https://github.com/sgl-project/sglang/pull/39765): Publish Mamba cache updates before dependent batches capture stale KV mappings
- [SGLang #40103](https://github.com/sgl-project/sglang/pull/40103): Reject developer messages silently dropped by templates
- [verl #7597](https://github.com/verl-project/verl/pull/7597): Validate actor FSDP strategy
- [verl #7906](https://github.com/verl-project/verl/pull/7906): Track response truncation across context limits
- [Hermes Agent #113511](https://github.com/NousResearch/hermes-agent/pull/113511): Control partial-stream continuation for batch evaluation
- [Hermes Agent #113538](https://github.com/NousResearch/hermes-agent/pull/113538): Clarify API retry budgets and streaming defaults
- [Harbor #3965](https://github.com/harbor-framework/harbor/pull/3965): Reap Docker and Podman rootless probes

</details>

[All my PRs](https://github.com/search?q=author%3Ayuchenwang3+is%3Apr&type=pullrequests)

<!-- PR-PREVIEWS:END -->

Also: reviewer for [WSDM 2027](https://www.wsdm-conference.org/2027/).
