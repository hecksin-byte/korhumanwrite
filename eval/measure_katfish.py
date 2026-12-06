# Measure scan_ko.py on the KatFish dataset (Park et al., ACL 2025).
# usage: python -I measure_katfish.py <folder with essay.jsonl, abstract.jsonl>
# The dataset is not redistributed here; get it from github.com/Shinwoo-Park/katfishnet.
# For each item: share of human texts with >=1 hit, share of LLM texts with >=1 hit,
# and hits per 10k Hangul characters in each group.
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "korhumanwrite" / "tools"))
from scan_ko import ALL_ITEMS as ITEMS, scan  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
folder = Path(sys.argv[1])
for genre in ("essay", "abstract"):
    rows = [json.loads(l) for l in open(folder / f"{genre}.jsonl", encoding="utf-8")]
    groups = {"human": [], "llm": []}
    for r in rows:
        groups["human" if r["written_by"] == "human" else "llm"].append(r["text"])
    stats = {}
    for g, texts in groups.items():
        chars = sum(len(re.findall(r"[가-힣]", t)) for t in texts)
        any_hit = {k: 0 for k in ITEMS}
        n_hits = {k: 0 for k in ITEMS}
        for t in texts:
            res = scan(t)
            for k, v in res.items():
                n_hits[k] += len(v)
                any_hit[k] += bool(v)
        stats[g] = (len(texts), chars, any_hit, n_hits)
    nh, ch, ah, hh = stats["human"]
    nl, cl, al, hl = stats["llm"]
    print(f"\n=== {genre}: human {nh} texts / {ch} chars, LLM {nl} texts / {cl} chars")
    print(f"{'item':32} {'human %docs':>11} {'LLM %docs':>10} {'human /10k':>11} {'LLM /10k':>9} {'ratio':>6}")
    for k in ITEMS:
        rh = hh[k] / ch * 1e4 if ch else 0
        rl = hl[k] / cl * 1e4 if cl else 0
        ratio = (rl / rh) if rh else float("inf") if rl else 0
        print(f"{k[:32]:32} {ah[k] / nh * 100:10.1f}% {al[k] / nl * 100:9.1f}% {rh:11.2f} {rl:9.2f} {ratio:6.2f}")
