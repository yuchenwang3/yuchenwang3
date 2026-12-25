<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/name-dark.svg">
<img width="360" src="./assets/name-light.svg" alt="Yuchen (Ean) Wang">
</picture>

I'm a Research Intern at **[Kimi (Moonshot AI)](https://github.com/MoonshotAI)**. I work on **post-training for computer-use agents** and build benchmarks to check whether they complete tasks in software.

I'm pursuing an MCS at [UIUC](https://siebelschool.illinois.edu/). Previously, I worked on Alibaba's Accio team and studied AI in the Zhi Class at [Peking University](https://english.pku.edu.cn/).

[Website](https://yuchenwang3.github.io/) · [CV](https://yuchenwang3.github.io/CV.pdf) · [Scholar](https://scholar.google.com/citations?user=NharhG8AAAAJ) · [LinkedIn](https://www.linkedin.com/in/yuchen3) · [Email](mailto:yuchenwang0303@gmail.com) · [WeChat](https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/main/assets/wechat-qr.jpg)

### Selected research

**[CUAnything](https://yuchenwang3.github.io/projects/cuanything/)** · Turning Programmatic Workflows into Computer-Use Environments<br>
**Yuchen Wang**, Xiaoying Xing, Tianyu Liu, Kunyu Shi · Alibaba · 2026<br>
[arXiv:2612.02927](https://arxiv.org/abs/2612.02927) · [Project](https://yuchenwang3.github.io/projects/cuanything/) · [Results on GitHub](https://github.com/yuchenwang3/yuchenwang3.github.io/tree/main/projects/cuanything)<br>
We turned API workflows into graphical interfaces while keeping the original graders. On the same 600 AutomationBench tasks, DeepSeek V4.1 Flash completed **56.17% via API** and **9.17% via GUI**.

**[Occamy-1.0](https://accio-lab.github.io/occamy/)** · Core contributor at Alibaba · [Report](https://arxiv.org/abs/2609.11977) · [Model](https://huggingface.co/Accio-Lab/Occamy-1.0) · [Code](https://github.com/Accio-Lab/occamy)<br>
I built task generators, state-based graders, and asynchronous RL infrastructure for long-horizon tool use. Our 35B-A3B model raised the AutomationBench strict pass rate from 7.5% to 27.6% over its base model.

**[RareDx](https://openreview.net/forum?id=Y1xa7cmhcF)** · **ICLR 2027** · [arXiv](https://arxiv.org/abs/2609.35549)<br>
Bo Zhang<sup>&#42;</sup>, **Yuchen Wang**<sup>&#42;</sup>, Dongbai Li, Matthew Yu Heng Wong, Qingkai Zeng, Lijun Wang, Tien-Yin Wong, Peng Cui, Tianyu Liu<br>
We used a medical knowledge graph to give partial credit for related diagnoses. Across eight benchmarks, the full RareDx-27B system achieved 40.76% macro Hit@10.

**[Terminal-Bench-Science](https://github.com/harbor-framework/terminal-bench-science/pulls?q=author%3Ayuchenwang3)** · Task author<br>
I designed scientific tasks with reference solutions and automated graders that test agents on held-out data, including [Kepler light curves](https://github.com/harbor-framework/terminal-bench-science/pull/2843) and [GNSS station velocities](https://github.com/harbor-framework/terminal-bench-science/pull/2864).

**[OneReel](https://arxiv.org/abs/2611.10594)** · UIUC · 2026<br>
Wei Zhang<sup>&#42;</sup>, **Yuchen Wang**<sup>&#42;</sup>, Tianrui Feng, Hongrui Wu, Chenfeng Xu, Fan Lai<br>
Sharing a few representative frames across scenes sped up video generation by 1.7–4.9× over dense attention across four models, without retraining.

<sub>&#42; Equal contribution</sub>

<details>
<summary>Course projects and undergraduate thesis</summary>

- [Adaptive prompt packing](https://yuchenwang3.github.io/assets/pdf/projects/dynamic-prefill-online-packing-report.pdf)
- [GPT-2 CUDA kernels](https://yuchenwang3.github.io/assets/pdf/projects/gpt2-processing-unit-report.pdf)
- [Reinforcement learning for legal reasoning](https://yuchenwang3.github.io/assets/pdf/projects/legal-reasoning-thesis.pdf)

</details>

### Open source

<!-- PR-PREVIEWS:START -->

16 merged PRs across 11 projects.

- [NeMo RL #4193](https://github.com/NVIDIA-NeMo/RL/pull/4193) · Rendered each evaluation conversation once to prevent duplicate system messages and start tokens.
- [vLLM #54699](https://github.com/vllm-project/vllm/pull/54699) · Halved peak memory for BF16 MoE weight conversion in a TP2 benchmark (7.88 → 3.94 GiB).
- [Megatron-LM #7864](https://github.com/NVIDIA/Megatron-LM/pull/7864) · Preserved Adam's step counters when restoring distributed checkpoints.
- [HF Datasets #8670](https://github.com/huggingface/datasets/pull/8670) · Preserved shard boundaries during streaming shuffle so DataLoader workers can divide the work.

<details>
<summary>Other merged PRs</summary>

- [NeMo RL #4176](https://github.com/NVIDIA-NeMo/RL/pull/4176) · Unify worker selection through configuration
- [NeMo Gym #2726](https://github.com/NVIDIA-NeMo/Gym/pull/2726) · Preserve HTTP errors across process boundaries (co-author)
- [mcore-bridge #211](https://github.com/modelscope/mcore-bridge/pull/211) · Scored packed QSA per document for a 2.7× speedup in an 8K selector benchmark.
- [Megatron Bridge #6312](https://github.com/NVIDIA-NeMo/Megatron-Bridge/pull/6312) · Make HF/Megatron comparison failures return a nonzero exit status
- [ms-swift #9591](https://github.com/modelscope/ms-swift/pull/9591) · Expose Muon coefficient selection
- [ms-swift #9598](https://github.com/modelscope/ms-swift/pull/9598) · Add order-preserving packing
- [ms-swift #9599](https://github.com/modelscope/ms-swift/pull/9599) · Pass through Muon Nesterov settings
- [ms-swift #9602](https://github.com/modelscope/ms-swift/pull/9602) · Warm up NCCL before training
- [FlashInfer #4984](https://github.com/flashinfer-ai/flashinfer/pull/4984) · Restored the missing K/V calibration scales in FP8 prefill.
- [vime #337](https://github.com/vllm-project/vime/pull/337) · Forward recompute flags; fix hybrid models
- [Emerging Optimizers #230](https://github.com/NVIDIA-NeMo/Emerging-Optimizers/pull/230) · Keep Muon scale-invariant
- [FlashAttention #2507](https://github.com/Dao-AILab/flash-attention/pull/2507) · Prevent redundant backward-kernel recompilation with stable cache keys, without CPU–GPU sync ([my fix was adopted by the PR author](https://github.com/Dao-AILab/flash-attention/pull/2507#issuecomment-4921776396))
- [vLLM #58219](https://github.com/vllm-project/vllm/pull/58219) · Clarify Qwen3 parser boundary tokens in custom grammars

</details>

<details>
<summary>In review (24)</summary>

- [Terminal-Bench-Science #2841](https://github.com/harbor-framework/terminal-bench-science/pull/2841) · Task: voice perturbation analysis, graded on 136 withheld recordings
- [Terminal-Bench-Science #2843](https://github.com/harbor-framework/terminal-bench-science/pull/2843) · Task: red-giant asteroseismology, graded on 70 withheld light curves
- [Terminal-Bench-Science #2864](https://github.com/harbor-framework/terminal-bench-science/pull/2864) · Task: GNSS station velocities with paired accuracy and uncertainty gates
- [Terminal-Bench-Science #2866](https://github.com/harbor-framework/terminal-bench-science/pull/2866) · Task: cortical layer analysis on sections from an unseen donor
- [Terminal-Bench-Science #3140](https://github.com/harbor-framework/terminal-bench-science/pull/3140) · Task: palaeomagnetic remanence directions, graded on 45 withheld sites
- [NeMo RL #3943](https://github.com/NVIDIA-NeMo/RL/pull/3943) · Bypass driver tensor materialization in distillation; 4.4–5.3× faster transfers in a controlled Ray benchmark
- [mcore-bridge #212](https://github.com/modelscope/mcore-bridge/pull/212) · Preserve low-precision rounding in gated residual mixing
- [mcore-bridge #213](https://github.com/modelscope/mcore-bridge/pull/213) · Bound PLE backward's extra workspace through chunked token reductions
- [slime #2412](https://github.com/THUDM/slime/pull/2412) · Score fan-out rollout samples as a flat group
- [vLLM #68261](https://github.com/vllm-project/vllm/pull/68261) · Clamp non-finite prompt and output logprobs across serving endpoints to prevent JSON serialization failures
- [Megatron-LM #5395](https://github.com/NVIDIA/Megatron-LM/pull/5395) · Skip gradient clipping for Muon
- [Megatron-LM #5396](https://github.com/NVIDIA/Megatron-LM/pull/5396) · Fuse GDN Q/K normalization to remove an extra backward activation buffer
- [Megatron-LM #5400](https://github.com/NVIDIA/Megatron-LM/pull/5400) · Route GDN input projections to Adam
- [Megatron-LM #5431](https://github.com/NVIDIA/Megatron-LM/pull/5431) · Exclude GDN input projections from global clipping
- [Megatron-LM #5463](https://github.com/NVIDIA/Megatron-LM/pull/5463) · Enable selective Mamba mixer recompute to save activation memory without full-layer recomputation
- [Megatron-LM #7881](https://github.com/NVIDIA/Megatron-LM/pull/7881) · Reuse packed chunkwise CP metadata across GDN and KDA layers
- [SGLang #38063](https://github.com/sgl-project/sglang/pull/38063) · Explain cold MXFP4 JIT startup
- [SGLang #39765](https://github.com/sgl-project/sglang/pull/39765) · Publish Mamba cache updates before dependent batches capture stale KV mappings
- [SGLang #40103](https://github.com/sgl-project/sglang/pull/40103) · Reject developer messages silently dropped by templates
- [verl #7597](https://github.com/verl-project/verl/pull/7597) · Validate actor FSDP strategy
- [verl #7906](https://github.com/verl-project/verl/pull/7906) · Track response truncation across context limits
- [Hermes Agent #113511](https://github.com/NousResearch/hermes-agent/pull/113511) · Control partial-stream continuation for batch evaluation
- [Hermes Agent #113538](https://github.com/NousResearch/hermes-agent/pull/113538) · Clarify API retry budgets and streaming defaults
- [Harbor #3965](https://github.com/harbor-framework/harbor/pull/3965) · Reap Docker and Podman rootless probes

</details>

[All my PRs](https://github.com/search?q=author%3Ayuchenwang3+is%3Apr&type=pullrequests)

<!-- PR-PREVIEWS:END -->

Reviewer for [WSDM 2027](https://www.wsdm-conference.org/2027/).

### Activity

<p>
<a href="https://github.com/yuchenwang3"><picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/widgets/activity-dark.svg">
<img width="49%" src="./assets/widgets/activity-light.svg" alt="Contribution activity over 26 weeks">
</picture></a>
<a href="https://github.com/yuchenwang3"><picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/widgets/languages-dark.svg">
<img width="49%" src="./assets/widgets/languages-light.svg" alt="Languages in my public repositories">
</picture></a>
</p>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/output/github-snake-dark.svg">
<img width="100%" src="https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/output/github-snake.svg" alt="Snake eating my GitHub contribution graph">
</picture>
