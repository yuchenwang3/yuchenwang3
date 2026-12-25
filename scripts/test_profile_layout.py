import json
from pathlib import Path
import unittest

from profile_layout import contribution_section, render_readme, PROJECTS, HIGHLIGHTS
from refresh_pr_cards import SELECTED

ROOT = Path(__file__).resolve().parents[1]


class ProfileLayoutTest(unittest.TestCase):
    def setUp(self):
        self.prs = json.loads((ROOT / "assets/prs/snapshot.json").read_text())["pull_requests"]
        self.visible = [p for p in self.prs if p["state"] in ("merged", "open")]

    def test_deterministic_readme(self):
        self.assertEqual((ROOT / "README.md").read_text(), render_readme(self.prs))

    def test_research_links_and_focus(self):
        top = render_readme(self.prs).split("<!-- PR-PREVIEWS:START -->")[0]
        self.assertIn("Kimi (Moonshot AI)", top)
        self.assertIn("computer-use agents", top)
        self.assertIn("ICLR 2027", top)
        self.assertIn("https://openreview.net/forum?id=Y1xa7cmhcF", top)
        self.assertIn("https://arxiv.org/abs/2609.35549", top)
        self.assertIn("https://arxiv.org/abs/2612.02927", top)
        self.assertIn("https://yuchenwang3.github.io/projects/cuanything/", top)
        self.assertIn("https://github.com/yuchenwang3/yuchenwang3.github.io/tree/main/projects/cuanything", top)
        self.assertLess(top.index("[CUAnything]"), top.index("[Occamy-1.0]"))

    def test_paper_bylines(self):
        research = render_readme(self.prs).split("### Selected research")[1].split("<details>")[0]
        self.assertEqual(research.count("**Yuchen Wang**"), 3)
        self.assertIn("**Yuchen Wang**, Xiaoying Xing", research)
        self.assertIn("Bo Zhang<sup>&#42;</sup>, **Yuchen Wang**<sup>&#42;</sup>, Dongbai Li", research)
        self.assertIn("Wei Zhang<sup>&#42;</sup>, **Yuchen Wang**<sup>&#42;</sup>, Tianrui Feng", research)
        self.assertEqual(research.count("<sup>&#42;</sup>"), 4)
        self.assertEqual(research.count("&#42; Equal contribution"), 1)
        self.assertNotIn("first author", research.lower())

    def test_pending_highlight_is_only_listed_under_review(self):
        pr = next(p for p in self.prs if (p["repo"], p["number"]) == HIGHLIGHTS[0])
        block = contribution_section([dict(pr, state="open")])
        self.assertEqual(block.count(pr["url"]), 1)
        self.assertNotIn(pr["url"], block.split("<details>", 1)[0])

    def test_every_visible_pr_listed_once(self):
        block = contribution_section(self.prs)
        for p in self.visible:
            self.assertEqual(block.count(f"]({p['url']})"), 1, p["url"])

    def test_closed_prs_are_hidden(self):
        block = contribution_section(self.prs)
        for p in self.prs:
            if p["state"] not in ("merged", "open"):
                self.assertNotIn(p["url"], block)

    def test_highlights_come_first(self):
        block = contribution_section(self.prs)
        head = block.split("<details>", 1)[0]
        for repo, number in HIGHLIGHTS:
            self.assertIn(f"/{repo}/pull/{number})", head)

    def test_counts_match_snapshot(self):
        merged = sum(p["state"] == "merged" and p.get("role") != "adopted_solution" for p in self.visible)
        pending = sum(p["state"] == "open" for p in self.visible)
        block = contribution_section(self.prs)
        self.assertIn(f"{merged} merged PRs", block)
        self.assertIn(f"In review ({pending})", block)

    def test_attribution_is_explicit(self):
        block = contribution_section(self.prs)
        self.assertIn("(co-author)", block)
        self.assertIn("#issuecomment-4921776396", block)

    def test_inventory_is_consistent(self):
        self.assertEqual(set(SELECTED), {(p["repo"], p["number"]) for p in self.prs})
        self.assertEqual(len(PROJECTS), len({p[0] for p in PROJECTS}))
        self.assertTrue({p["repo"] for p in self.prs} <= {p[0] for p in PROJECTS})

    def test_refresh_markers_present(self):
        readme = render_readme(self.prs)
        self.assertEqual(readme.count("<!-- PR-PREVIEWS:START -->"), 1)
        self.assertEqual(readme.count("<!-- PR-PREVIEWS:END -->"), 1)

    def test_status_transitions(self):
        pr = dict(self.visible[0], state="open")
        self.assertIn("In review (1)", contribution_section([pr]))
        pr["state"] = "closed"
        self.assertNotIn(pr["url"], contribution_section([pr]))

    def test_no_scripts_or_trackers(self):
        readme = render_readme(self.prs)
        self.assertNotIn("<script", readme)
        self.assertNotIn("komarev.com", readme)


if __name__ == "__main__":
    unittest.main()
