#!/usr/bin/env python3
"""Index an econ replication package (Stata / R / Python / Julia / MATLAB).

Tree-sitter has no Stata grammar, so this is a line-based scanner. It records,
with file:line anchors, what the read-code skill needs to compare against a paper:
estimation commands (with cluster / FE / IV / weights options), data inputs,
sample restrictions, variable-trimming steps, random seeds and package calls.

Usage:
    python tools/replication_index.py <package_dir> --output papers/xxx/metadata/code/index.json
"""
import argparse
import json
import re
from pathlib import Path

EXTS = {".do", ".ado", ".r", ".rmd", ".py", ".jl", ".m", ".sas"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".ipynb_checkpoints"}

# command/function names that run an estimation
EST = re.compile(
    r"\b(reghdfe|areg|xtreg|xtivreg2?|ivreghdfe|ivreg2|ivregress|ivprobit|regress|reg|probit|logit|"
    r"ppmlhdfe|poisson|xtabond2?|xtdpdsys|csdid|did_imputation|did_multiplegt\w*|eventstudyinteract|"
    r"jwdid|rdrobust|rdbwselect|synth\w*|teffects|psmatch2|qreg|sureg|nl|gmm|"
    r"feols|fepois|felm|lm|glm|plm|ivreg|iv_robust|lm_robust|feglm|did|att_gt|rdrobust|"
    r"OLS|ols|smf\.ols|PanelOLS|IV2SLS|IVGMM|Logit|Probit)\b\s*[\(\s]"
)
CLUSTER = re.compile(r"(cluster\s*\(([^)]*)\)|vce\s*\(\s*cluster\s+([^)]*)\)|cluster\s*=\s*([^,)]*)|~\s*[\w+]+\s*\|\s*[\w+ ]*\|[^|]*\|\s*([\w+ ]+))")
FE = re.compile(r"(absorb\s*\(([^)]*)\)|\bfe\b|i\.\w+|\|\s*[\w\^+ ]+\s*\|?|fixed\s*effects?)", re.I)
WEIGHT = re.compile(r"\[(?:[apif]weight|weight)s?\s*=\s*[^\]]+\]|weights\s*=\s*\w+")
DATA = re.compile(r"\b(use|import\s+(?:delimited|excel|sas)|merge\s+\S+\s+\S+|append\s+using|read_csv|read_dta|read_excel|"
                  r"readr::read_\w+|haven::read_\w+|fread|load\()\b.*", re.I)
SAMPLE = re.compile(r"^\s*(keep\s+if|drop\s+if|drop\s+in|keep\s+in|filter\(|subset\(|df\s*=\s*df\[|\.query\()", re.I)
TRIM = re.compile(r"(winsor2?|winsorize|trim|truncate|_pctile|pctile|clip\(|quantile\()", re.I)
SEED = re.compile(r"(set\s+seed\s+\d+|set\.seed\(\d+\)|np\.random\.seed\(\d+\)|random_state\s*=\s*\d+)", re.I)
PKG = re.compile(r"^\s*(ssc\s+install\s+\S+|net\s+install\s+\S+|library\(\S+\)|require\(\S+\)|import\s+\S+|from\s+\S+\s+import)", re.I)


def logical_lines(text: str):
    """Yield (start_line, joined_text), joining Stata `///` and trailing-comma continuations."""
    buf, start = [], 1
    for i, raw in enumerate(text.splitlines(), 1):
        line = re.sub(r"(^\s*\*.*$|\s//\s.*$)", "", raw).rstrip()  # drop Stata comments
        if not buf:
            start = i
        if line.endswith("///"):
            buf.append(line[:-3])
            continue
        buf.append(line)
        yield start, " ".join(s.strip() for s in buf).strip()
        buf = []
    if buf:
        yield start, " ".join(s.strip() for s in buf).strip()


def scan_file(path: Path, root: Path) -> dict:
    rel = str(path.relative_to(root))
    text = path.read_text(encoding="utf-8", errors="ignore")
    out = {"file": rel, "estimations": [], "data_inputs": [], "sample_ops": [],
           "trimming": [], "seeds": [], "packages": []}
    for ln, s in logical_lines(text):
        if not s or s.startswith(("#", "//")):
            continue
        item = {"line": ln, "text": s[:300]}
        if EST.search(s):
            cl = CLUSTER.search(s)
            fe = FE.search(s)
            item.update({
                "cmd": EST.search(s).group(1),
                "cluster": (cl.group(0) if cl else None),
                "fe_or_absorb": (fe.group(0).strip() if fe else None),
                "iv": bool(re.search(r"\(\s*[\w. ]+\s*=\s*[\w. ]+\)|ivreg|ivregress|ivreghdfe|IV2SLS|\|\s*[\w.+ ]+\s*\|", s)),
                "weights": (WEIGHT.search(s).group(0) if WEIGHT.search(s) else None),
            })
            out["estimations"].append(item)
        if DATA.search(s):
            out["data_inputs"].append(item)
        if SAMPLE.search(s):
            out["sample_ops"].append(item)
        if TRIM.search(s):
            out["trimming"].append(item)
        if SEED.search(s):
            out["seeds"].append(item)
        if PKG.search(s):
            out["packages"].append(item)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("package_dir")
    ap.add_argument("--output", required=True)
    a = ap.parse_args()
    root = Path(a.package_dir).resolve()
    files = [p for p in sorted(root.rglob("*"))
             if p.is_file() and p.suffix.lower() in EXTS and not (set(p.parts) & SKIP_DIRS)]
    docs = [str(p.relative_to(root)) for p in sorted(root.rglob("*"))
            if p.is_file() and re.match(r"(readme|data.?availability)", p.name, re.I)]
    entries = [scan_file(p, root) for p in files]
    index = {
        "root": str(root),
        "readmes": docs,
        "n_files": len(entries),
        "totals": {k: sum(len(e[k]) for e in entries)
                   for k in ("estimations", "data_inputs", "sample_ops", "trimming", "seeds", "packages")},
        "files": entries,
    }
    out = Path(a.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"Indexed {len(entries)} files -> {out}  {index['totals']}")


if __name__ == "__main__":
    main()
