"""Plain-markdown profile README."""
from html import escape
from urllib.parse import quote

from profile_art import PR_DESIGN
from render_contacts import CONTACTS

# Hugging Face downloadsAllTime for all 12 official quantized Occamy repos.
# Source: /api/models?author=Accio-Lab&expand[]=downloadsAllTime (2026-11-05).
QUANTIZED_DOWNLOADS = {  # kept for reference
    "GGUF": 1176549, "APEX-GGUF": 5118, "FP8": 688, "NVFP4": 4770,
    "MLX-3bit": 833, "MLX-4bit": 1089, "MLX-5bit": 294,
    "MLX-6bit": 511, "MLX-8bit": 157, "MLX-mxfp4": 327,
    "MLX-mxfp8": 73, "MLX-nvfp4": 355,
}


def occamy_downloads_note():
    return "1.5M+ downloads on Hugging Face, counting official and community quantizations"


TYPING_LINES = [
    "Post-training for tool-using agents",
    "SFT · RL · environments · graders",
    "Core contributor to Occamy-1.0",
    "16 merged PRs upstream and counting",
]


def typing_header():
    from urllib.parse import quote
    lines = ";".join(TYPING_LINES)
    url = ("https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&duration=3200&pause=900"
           "&color=2F81F7&center=false&vCenter=true&width=520&height=36&lines=" + quote(lines, safe=";"))
    return f'<a href="https://yuchenwang3.github.io/"><img src="{url}" alt="{escape(" / ".join(TYPING_LINES))}"></a>'


BADGES = [
    ("Website", "https://yuchenwang3.github.io/", "24292F", "site-icon"),
    ("CV", "https://yuchenwang3.github.io/CV.pdf", "455A64", "readthedocs"),
    ("Scholar", "https://scholar.google.com/citations?user=NharhG8AAAAJ", "4285F4", "googlescholar"),
    ("LinkedIn", "https://www.linkedin.com/in/yuchen3", "0A66C2", "linkedin"),
    ("Email", "mailto:yuchenwang0303@gmail.com", "D14836", "gmail"),
    ("WeChat", "https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/main/assets/wechat-qr.jpg", "07C160", "wechat"),
]

# Tool badges: each project's official logo in its original colours on a light
# tint of its brand colour. Single-colour marks come from Simple Icons;
# multi-colour logos are pre-rendered local badges (see render_local_badges.py).
STACK = [
    # (label, logo, background, logo colour)
    ("PyTorch", "pytorch", "FDE6E1", "EE4C2C"),
    ("CUDA", "nvidia", "ECF5DB", "76B900"),
    ("Megatron--LM", "nvidia", "ECF5DB", "76B900"),
    ("Ray", "ray", "DCEFFD", "028CF0"),
    ("vLLM", "local:assets/badges/vllm.svg", "E2F2FF", None),
    ("SGLang", "local:assets/badges/sglang.svg", "FBE5D9", None),
    ("Hugging Face", "local:assets/badges/hugging-face.svg", "FFF4C7", None),
    ("Python", "local:assets/badges/python.svg", "E3ECF3", None),
]


def data_uri(rel_path, mime):
    import base64
    from pathlib import Path
    raw = (Path(__file__).resolve().parents[1] / rel_path).read_bytes()
    return f"data:{mime};base64," + base64.b64encode(raw).decode()


def site_icon_data_uri():
    return data_uri("assets/site-icon.svg", "image/svg+xml")


def badge(label, color, logo, url=None, logo_color=None):
    if logo.startswith("local:"):  # a pre-rendered badge stored in this repo
        img = f'<img src="./{logo[6:]}" alt="{escape(label.replace("--", "-"))}">'
        return f'<a href="{escape(url, quote=True)}">{img}</a>' if url else img
    if logo == "site-icon":  # the website's own favicon
        logo_part = "&amp;logo=" + quote(site_icon_data_uri(), safe="")
    elif logo.startswith("file:"):  # an official logo stored in this repo
        logo_part = "&amp;logo=" + quote(data_uri(logo[5:], "image/png"), safe="")
    else:
        logo_color = logo_color or ("black" if color == "FFD21E" else "white")
        logo_part = f"&amp;logo={logo}&amp;logoColor={logo_color}"
    img = (f'<img src="https://img.shields.io/badge/{quote(label, safe="-")}-{color}?style=flat-square'
           f'{logo_part}" alt="{escape(label.replace("--", "-"))}">')
    return f'<a href="{escape(url, quote=True)}">{img}</a>' if url else img


def intro_section():
    links = "\n".join(badge(label, color, logo, url) for label, url, color, logo in BADGES)
    stack = "\n".join(badge(label, bg, logo, logo_color=lc) for label, logo, bg, lc in STACK)
    return f'''<picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/name-dark.svg">
<img height="64" src="./assets/name-light.svg" alt="Yuchen (Ean) Wang">
</picture>

{typing_header()}

I'm a CS master's student at UIUC and a research intern on Alibaba's Accio team. I work on post-training for
tool-using agents, and on the environments, graders and training infrastructure that go with it.
Before UIUC I studied AI at Peking University (Zhi Class).

<p>
{links}
</p>

<p>
{stack}
</p>

'''


def research_section():
    return '''### 🔬 Research

- **[Occamy-1.0](https://accio-lab.github.io/occamy/)** (core contributor). A 35B-A3B agent model for long-horizon tool use.
  I worked on the post-training recipe, async RL infrastructure and task/grader generation.
  AutomationBench strict pass rate went from 7.5% to 27.6% over the base model; ''' + occamy_downloads_note() + '''.
  [report](https://arxiv.org/abs/2609.11977) · [model](https://huggingface.co/Accio-Lab/Occamy-1.0) · [code](https://github.com/Accio-Lab/occamy)
- **[CUAnything](https://arxiv.org/abs/2612.02927)** (first author). Turns API-based workflow benchmarks into GUI environments
  for computer-use agents. On the same 600 AutomationBench tasks, DeepSeek V4.1 Flash solves 56% through the API and 9% through the GUI.
- **[RareDx](https://arxiv.org/abs/2609.35549)** (co-first author). Graph-grounded RL for rare-disease diagnosis.
- **[OneReel](https://arxiv.org/abs/2611.10594)** (co-first author). Multi-scene video generation with full attention inside each scene and a small shared memory across scenes. Without retraining: 1.7–4.9× faster than dense attention and 1.2–2.2× faster than sparse-attention methods across four video models, with text-following accuracy up 34–37 points.
- Smaller projects: [adaptive prompt packing](https://yuchenwang3.github.io/assets/pdf/projects/dynamic-prefill-online-packing-report.pdf),
  [GPT-2 CUDA kernels](https://yuchenwang3.github.io/assets/pdf/projects/gpt2-processing-unit-report.pdf),
  [RL for legal reasoning](https://yuchenwang3.github.io/assets/pdf/projects/legal-reasoning-thesis.pdf) (undergrad thesis).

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
    ("vllm-project/vllm", 54699): "convert BF16 MoE weights in place, halving peak memory while loading (7.88 → 3.94 GiB)",
    ("flashinfer-ai/flashinfer", 4984): "FP8 KV prefill was silently dropping the K/V scales; put them back",
    ("NVIDIA/Megatron-LM", 7864): "keep Adam's step counter when restoring a distributed checkpoint",
    ("NVIDIA-NeMo/RL", 4193): "eval prompts were rendered piecemeal (duplicate system/start tokens); render the whole conversation once",
    ("huggingface/datasets", 8670): "keep source shards through a streaming shuffle so DataLoader workers can still split the work (4 workers over 19 shards)",
    ("modelscope/mcore-bridge", 211): "score packed QSA per document instead of across the whole pack (2.7× faster selector)",
}

# A short front-page selection; each also appears in the complete disclosure.
HIGHLIGHTS = [
    ("vllm-project/vllm", 54699),
    ("flashinfer-ai/flashinfer", 4984),
    ("NVIDIA/Megatron-LM", 7864),
    ("NVIDIA-NeMo/RL", 4193),
    ("huggingface/datasets", 8670),
    ("modelscope/mcore-bridge", 211),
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
    return f'- [{names[p["repo"]]} #{p["number"]}]({p["url"]}): {label}{credit}'


def contribution_section(prs):
    # Keep the full snapshot for history/refresh, but only show active or merged work.
    visible = [p for p in prs if p["state"] in ("merged", "open")]
    names = {repo: name for repo, name, _ in PROJECTS}
    order = {repo: i for i, (repo, _, _) in enumerate(PROJECTS)}
    merged = [p for p in visible if p["state"] == "merged"]
    pending = [p for p in visible if p["state"] == "open"]
    merged_count = sum(p.get("role") != "adopted_solution" for p in merged)
    projects = len({p["repo"] for p in merged if p.get("role") != "adopted_solution"})
    by_key = {(p["repo"], p["number"]): p for p in visible}
    picks = [by_key[k] for k in HIGHLIGHTS if k in by_key]
    rest = sorted((p for p in merged if p not in picks), key=lambda p: (order[p["repo"]], p["number"]))
    pending.sort(key=lambda p: (order[p["repo"]], p["number"]))
    out = [f"\n\n{merged_count} merged PRs across {projects} projects so far. A few I'd point to:\n"]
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
            + "### 🛠️ Open source\n\n<!-- PR-PREVIEWS:START -->"
            + contribution_section(prs) + "<!-- PR-PREVIEWS:END -->\n"
            + "\nAlso: reviewer for [WSDM 2027](https://www.wsdm-conference.org/2027/).\n"
            + activity_section())


def activity_section():
    snake = "https://raw.githubusercontent.com/yuchenwang3/yuchenwang3/output/"
    widgets = "\n".join(f'''<a href="https://github.com/yuchenwang3"><picture>
<source media="(prefers-color-scheme: dark)" srcset="./assets/widgets/{kind}-dark.svg">
<img width="49%" src="./assets/widgets/{kind}-light.svg" alt="{alt}">
</picture></a>''' for kind, alt in [("activity", "Contribution activity over 26 weeks"),
                                 ("languages", "Languages in my public repositories")])
    return f'''
### 📈 Activity

<p>
{widgets}
</p>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="{snake}github-snake-dark.svg">
<img width="100%" src="{snake}github-snake.svg" alt="Snake eating my GitHub contribution graph">
</picture>
'''
