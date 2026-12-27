#!/usr/bin/env python3
"""Runs the cases in evals/ with four setups and prints how often each passes:
the MCP alone, with the skills, with rule.md, and with both.

Usage: python3 scripts/compare.py [--model haiku] [--runs 3] [--case name]
The MCP is simulated, so no memory is read or written. It uses your Claude plan.
"""
import argparse, json, pathlib, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
SETUPS = ["mcp", "mcp+skills", "mcp+rule", "mcp+skills+rule"]


def prepare(setup, folder, rule):
    skip = shutil.ignore_patterns("results")
    shutil.copytree(ROOT / ".claude-plugin", folder / ".claude-plugin")
    shutil.copytree(ROOT / "evals", folder / "evals", ignore=skip)
    if "skills" in setup:
        shutil.copytree(ROOT / "skills", folder / "skills")
    # The simulated server does not send the instructions the real one does.
    text = (ROOT / "evals/server-instructions.txt").read_text().strip()
    if "rule" in setup:
        text += "\n\n" + pathlib.Path(rule).read_text().strip()
    for prompt in folder.glob("evals/*/prompt.md"):
        body = prompt.read_text()
        prompt.write_text(body.replace("---\n", "---\nappend_system_prompt: " + json.dumps(text) + "\n", 1))


def run(setup, args):
    with tempfile.TemporaryDirectory(prefix="mnemosine-eval-") as tmp:
        folder = pathlib.Path(tmp) / "plugin"
        folder.mkdir()
        prepare(setup, folder, args.rule)
        out = pathlib.Path(tmp) / "result.json"
        command = ["claude", "plugin", "eval", str(folder), "--model", args.model, "--runs", str(args.runs), "-j", "3",
                   "--ablation", "none", "--no-publish", "--trust-plugin", "--max-cost-usd", "1", "--json", str(out)]
        if args.case:
            command += ["--case", args.case]
        done = subprocess.run(command, capture_output=True, text=True)
        if not out.exists():
            raise SystemExit(f"{setup}: {done.stderr or done.stdout}")
        return json.loads(out.read_text())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--case")
    parser.add_argument("--setups", nargs="+", choices=SETUPS, default=SETUPS)
    parser.add_argument("--rule", default=str(ROOT / "rule.md"), help="another rule to try")
    parser.add_argument("--json", help="also write the full results here")
    args = parser.parse_args()
    with ThreadPoolExecutor(3) as pool:
        results = dict(zip(args.setups, pool.map(lambda s: run(s, args), args.setups)))
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(results))
    table, totals, errors = {}, {s: [0, 0] for s in args.setups}, 0
    for setup, result in results.items():
        for case in result["cases"]:
            runs = case["arms"]["with"]
            errors += sum(bool(r["error"]) for r in runs)
            passed = sum(r["score"] == 1 for r in runs)
            table.setdefault(case.get("name") or case["id"], {})[setup] = f"{passed}/{len(runs)}"
            totals[setup][0] += passed
            totals[setup][1] += len(runs)
    print("| Case | " + " | ".join(args.setups) + " |\n|---|" + "---|" * len(args.setups))
    for name, row in sorted(table.items()):
        print(f"| {name} | " + " | ".join(row.get(s, "-") for s in args.setups) + " |")
    print("| **Total** | " + " | ".join(f"**{a}/{b}**" for a, b in totals.values()) + " |")
    print(f"\n{args.model}, {args.runs} runs per case, runs with an error: {errors}, "
          f"list price {sum(r['costUsd'] for r in results.values()):.2f} USD")


if __name__ == "__main__":
    main()
