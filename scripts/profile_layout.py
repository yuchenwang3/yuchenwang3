"""Render the GitHub profile from the public PR snapshot."""
from profile_art import PR_DESIGN
from render_contacts import CONTACTS


def intro_section():
    # Keep the name artwork and make all links readable with images disabled.
    links = dict(CONTACTS, cv=("CV", "https://yuchenwang3.github.io/CV.pdf"))
    order = ("website", "cv", "scholar", "linkedin", "email", "wechat")
    nav = " · ".join(f"[{links[k][0].split(' · ')[0]}]({links[k][1]})" for k in order)
    return f'''<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/name-dark.svg">
<img width="360" src="./assets/name-light.svg" alt="Yuchen (Ean) Wang">
</picture>

I'm a Research Intern at **[Kimi (Moonshot AI)](https://github.com/MoonshotAI)**. I work on **post-training for computer-use agents** and build benchmarks to check whether they complete tasks in software.

I'm pursuing an MCS at [UIUC](https://siebelschool.illinois.edu/). Previously, I worked on Alibaba's Accio team and studied AI in the Zhi Class at [Peking University](https://english.pku.edu.cn/).

{nav}

'''


def research_section():
    return '''### Selected research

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

'''


PROJECTS = [
    ("harbor-framework/terminal-bench-science", "Terminal-Bench-Science", 256467836),
    ("NVIDIA-NeMo/RL", "NeMo RL", 213689629),
    ("NVIDIA-NeMo/Gym", "NeMo Gym", 213689629),
    ("huggingface/datasets", "HF Datasets", 25720743),
    ("modelscope/mcore-bridge", "mcore-bridge", 109945100),
    ("NVIDIA-NeMo/Megatron-Bridge", "Megatron Bridge", 213689629),
    ("THUDM/slime", "slime", 48590610),
    ("modelscope/ms-swift", "ms-swift", 109945100),
    ("flashinfer-ai/flashinfer", "FlashInfer", 145061914),
    ("vllm-project/vime", "vime", 136984999),
    ("NVIDIA-NeMo/Emerging-Optimizers", "Emerging Optimizers", 213689629),
    ("Dao-AILab/flash-attention", "FlashAttention", 139507659),
    ("vllm-project/vllm", "vLLM", 136984999),
    ("NVIDIA/Megatron-LM", "Megatron-LM", 1728152),
    ("sgl-project/sglang", "SGLang", 147780389),
    ("verl-project/verl", "verl", 212961691),
    ("NousResearch/hermes-agent", "Hermes Agent", 134168893),
    ("harbor-framework/harbor", "Harbor", 256467836),
    ("huggingface/trl", "TRL", 25720743),
]

PR_LABELS = {
    ("harbor-framework/terminal-bench-science", 3140): "Task: palaeomagnetic remanence directions, graded on 45 withheld sites",
    ("harbor-framework/terminal-bench-science", 2841): "Task: voice perturbation analysis, graded on 136 withheld recordings",
    ("harbor-framework/terminal-bench-science", 2843): "Task: red-giant asteroseismology, graded on 70 withheld light curves",
    ("harbor-framework/terminal-bench-science", 2864): "Task: GNSS station velocities with paired accuracy and uncertainty gates",
    ("harbor-framework/terminal-bench-science", 2866): "Task: cortical layer analysis on sections from an unseen donor",
    ("harbor-framework/harbor", 3965): "Reap Docker and Podman rootless probes",
    ("huggingface/datasets", 8670): "Preserve source shards during streaming shuffle so four workers can share 19 shards",
    ("modelscope/mcore-bridge", 211): "Score packed QSA within each document; 2.70× faster in an 8K synthetic selector benchmark",
    ("modelscope/mcore-bridge", 212): "Preserve low-precision rounding in gated residual mixing",
    ("modelscope/mcore-bridge", 213): "Bound PLE backward's extra workspace through chunked token reductions",
    ("NVIDIA-NeMo/Megatron-Bridge", 6315): "Add Bridge-local Qwen4-Exp text-decoder support; GPU integration is pending",
    ("NVIDIA-NeMo/Megatron-Bridge", 6312): "Make HF/Megatron comparison failures return a nonzero exit status",
    ("NVIDIA/Megatron-LM", 7864): "Preserve native Adam step counters across checkpoint restoration",
    ("NVIDIA/Megatron-LM", 7881): "Reuse packed chunkwise CP metadata across GDN and KDA layers",
    ("vllm-project/vllm", 68261): "Clamp non-finite prompt and output logprobs across serving endpoints to prevent JSON serialization failures",
    ("vllm-project/vllm", 58219): "Clarify Qwen3 parser boundary tokens in custom grammars",
    ("THUDM/slime", 2412): "Score fan-out rollout samples as a flat group",
    ("vllm-project/vllm", 54699): "Remove full-weight copies during MoE loading; conversion peak 7.88 → 3.94 GiB in the exact-shape TP2 benchmark",
    ("NVIDIA-NeMo/RL", 3943): "Bypass driver tensor materialization in distillation; 4.4–5.3× faster transfers in a controlled Ray benchmark",
    ("NVIDIA/Megatron-LM", 5396): "Fuse GDN Q/K normalization to remove an extra backward activation buffer",
    ("NVIDIA/Megatron-LM", 5463): "Enable selective Mamba mixer recompute to save activation memory without full-layer recomputation",
    ("flashinfer-ai/flashinfer", 4984): "Restore K/V calibration in FP8 KV prefill, correcting silently mis-scaled attention outputs",
    ("NousResearch/hermes-agent", 100693): "Resolve local schema references so nested tool arguments reach handlers as objects, not JSON strings",
    ("NVIDIA-NeMo/RL", 4193): "Render evaluation prompts as one complete conversation, so scored text and token IDs come from the same prompt",
    ("NVIDIA-NeMo/RL", 4176): "Unify worker selection through configuration",
    ("sgl-project/sglang", 40103): "Reject developer messages silently dropped by templates",
    ("verl-project/verl", 7906): "Track response truncation across context limits",
    ("huggingface/trl", 7294): "Fix async checkpoint resume after stale rollout drops",
    ("sgl-project/sglang", 39765): "Publish Mamba cache updates before dependent batches capture stale KV mappings",
    ("NousResearch/hermes-agent", 113511): "Control partial-stream continuation for batch evaluation",
    ("NousResearch/hermes-agent", 113538): "Clarify API retry budgets and streaming defaults",
    ("modelscope/ms-swift", 9598): "Add order-preserving packing",
    ("modelscope/ms-swift", 9602): "Warm up NCCL before training",
    ("modelscope/ms-swift", 9599): "Pass through Muon Nesterov settings",
    ("modelscope/ms-swift", 9591): "Expose Muon coefficient selection",
    ("modelscope/ms-swift", 9600): "Align MoE router configuration types",
    ("vllm-project/vime", 337): "Forward recompute flags; fix hybrid models",
    ("vllm-project/vllm", 48284): "Skip layerwise reload for unquantized models",
    ("NVIDIA/Megatron-LM", 5400): "Route GDN input projections to Adam",
    ("NVIDIA/Megatron-LM", 5431): "Exclude GDN input projections from global clipping",
    ("NVIDIA/Megatron-LM", 5395): "Skip gradient clipping for Muon",
    ("NVIDIA-NeMo/RL", 2962): "Sanitize non-finite async log probabilities",
    ("NVIDIA-NeMo/RL", 2907): "Read environment names from multi-dataset configs",
    ("sgl-project/sglang", 38063): "Explain cold MXFP4 JIT startup",
    ("sgl-project/sglang", 31621): "Honor weight-check exclusions during reset",
    ("verl-project/verl", 7597): "Validate actor FSDP strategy",
    ("NVIDIA-NeMo/Gym", 1788): "Make rollout failures recoverable",
    ("NVIDIA-NeMo/Gym", 2726): "Preserve HTTP errors across process boundaries",
    ("Dao-AILab/flash-attention", 2507): "Prevent redundant backward-kernel recompilation with stable cache keys, without CPU–GPU sync",
}


# Shorter, plainer wording for the PRs shown up front.
PLAIN_NOTES = {
    ("vllm-project/vllm", 54699): "Halved peak memory for BF16 MoE weight conversion in a TP2 benchmark (7.88 → 3.94 GiB).",
    ("flashinfer-ai/flashinfer", 4984): "Restored the missing K/V calibration scales in FP8 prefill.",
    ("NVIDIA/Megatron-LM", 7864): "Preserved Adam's step counters when restoring distributed checkpoints.",
    ("NVIDIA-NeMo/RL", 4193): "Rendered each evaluation conversation once to prevent duplicate system messages and start tokens.",
    ("huggingface/datasets", 8670): "Preserved shard boundaries during streaming shuffle so DataLoader workers can divide the work.",
    ("modelscope/mcore-bridge", 211): "Scored packed QSA per document for a 2.7× speedup in an 8K selector benchmark.",
}

# A short front-page selection; each also appears in the complete disclosure.
HIGHLIGHTS = [
    ("NVIDIA-NeMo/RL", 4193),
    ("vllm-project/vllm", 54699),
    ("NVIDIA/Megatron-LM", 7864),
    ("huggingface/datasets", 8670),
]


def contribution_line(p, names):
    key = (p["repo"], p["number"])
    label = PR_LABELS.get(key)
    if label is None:
        label = " ".join(PR_DESIGN[key][4]) if key in PR_DESIGN else p["title"]
    credit = ""
    if p.get("role") == "coauthor":
        credit = " (co-author)"
    elif p.get("role") == "adopted_solution":
        credit = f' ([my fix was adopted by the PR author]({p["credit_url"]}))'
    label = PLAIN_NOTES.get(key, label)
    return f'- [{names[p["repo"]]} #{p["number"]}]({p["url"]}) · {label}{credit}'


def contribution_section(prs):
    # Keep the full snapshot for history/refresh, but only show active or merged work.
    visible = [p for p in prs if p["state"] in ("merged", "open")]
    names = {repo: name for repo, name, _ in PROJECTS}
    order = {repo: i for i, (repo, _, _) in enumerate(PROJECTS)}
    merged = [p for p in visible if p["state"] == "merged"]
    pending = [p for p in visible if p["state"] == "open"]
    merged_count = sum(p.get("role") != "adopted_solution" for p in merged)
    projects = len({p["repo"] for p in merged if p.get("role") != "adopted_solution"})
    by_key = {(p["repo"], p["number"]): p for p in merged}
    picks = [by_key[k] for k in HIGHLIGHTS if k in by_key]
    rest = sorted((p for p in merged if p not in picks), key=lambda p: (order[p["repo"]], p["number"]))
    pending.sort(key=lambda p: (order[p["repo"]], p["number"]))
    out = [f"\n\n{merged_count} merged PRs across {projects} projects.\n"]
    out += [contribution_line(p, names) for p in picks]
    if rest:
        out.append("\n<details>\n<summary>Other merged PRs</summary>\n")
        out += [contribution_line(p, names) for p in rest]
        out.append("\n</details>")
    if pending:
        out.append(f"\n<details>\n<summary>In review ({len(pending)})</summary>\n")
        out += [contribution_line(p, names) for p in pending]
        out.append("\n</details>")
    out.append("\n[All my PRs](https://github.com/search?q=author%3Ayuchenwang3+is%3Apr&type=pullrequests)\n\n")
    return "\n".join(out)


def render_readme(prs):
    return (intro_section() + research_section()
            + "### Open source\n\n<!-- PR-PREVIEWS:START -->"
            + contribution_section(prs) + "<!-- PR-PREVIEWS:END -->\n"
            + "\nReviewer for [WSDM 2027](https://www.wsdm-conference.org/2027/).\n"
            + activity_section())


def activity_section():
    snake = "https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/output/"
    widgets = "\n".join(f'''<a href="https://github.com/yuchenwang3"><picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/widgets/{kind}-dark.svg">
<img width="49%" src="./assets/widgets/{kind}-light.svg" alt="{alt}">
</picture></a>''' for kind, alt in [("activity", "Contribution activity over 26 weeks"),
                                 ("languages", "Languages in my public repositories")])
    return f'''
### Activity

<p>
{widgets}
</p>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="{snake}github-snake-dark.svg">
<img width="100%" src="{snake}github-snake.svg" alt="Snake eating my GitHub contribution graph">
</picture>
'''
