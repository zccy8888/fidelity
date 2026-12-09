#!/usr/bin/env python3
"""Fidelity 公开版验收 V1-V5（仅标准库，不依赖 Agent 运行时或特定安装路径）。

V1 frontmatter 合法性
V2 元数据 7 字段规范
V3 token 预算（L2 < 5k，L1 <= 200）
V4 示例自洽（doc_type 合法 + 无空引用）
V5 完整性（十节骨架 + references 5 + examples 3 + 无空文件）
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/fidelity/SKILL.md"
REFS = ROOT / "skills/fidelity/references"
EXAMPLES = REFS / "examples"
SEVEN = ["source", "fetched_at", "extractor", "content_sha256", "doc_type", "truncated", "source_note"]
DOC_TYPES = {"source-note", "summary", "translation", "analysis"}
BAD_FIELDS = ["fetchedat", "contentsha256", "sourceurl", "doctype", "sourcenote", "truncatedat"]
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]")

def split_fm(text):
    if not text.startswith("---"):
        return {}, text
    m = re.search(r"\n---\s*\n", text[3:])
    if not m:
        return {}, text
    yp = text[3 : m.start() + 3]
    fm = {}
    for line in yp.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end() + 3 :]

def est_tokens(t):
    if not t:
        return 0
    if t.isascii():
        return (len(t) + 3) // 4
    st = CJK_RE.sub("", t)
    return (len(t) - len(st)) + (len(st.encode("utf-8", "replace")) + 3) // 4

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"  {'PASS' if ok else 'FAIL'}  {name}  {' ' + str(detail) if detail else ''}")

print("=== V1: frontmatter 合法性 ===")
raw = SKILL.read_text(encoding="utf-8")
fm, body = split_fm(raw)
check("V1.以---开头", raw.startswith("---"))
check("V1.name非空", bool(fm.get("name")))
check("V1.description含Use when", bool(fm.get("description")) and "use when" in fm.get("description", "").lower())
check("V1.version", bool(fm.get("version")))

print("=== V2: 元数据 7 字段规范 ===")
ok_v2 = True
for ex in sorted(EXAMPLES.glob("*.md")):
    t = ex.read_text(encoding="utf-8")
    if not all(f in t for f in SEVEN):
        ok_v2 = False
        print(f"    {ex.name}: 缺字段")
check("V2.示例含7字段", ok_v2)
msp = (REFS / "metadata-spec.md").read_text(encoding="utf-8")
check("V2.无禁用错误字段名", not any(b in msp for b in BAD_FIELDS))

print("=== V3: token 预算 ===")
tok = est_tokens(body)
l1 = est_tokens(fm.get("name", "") + " " + fm.get("description", ""))
check("V3.Level2正文<5000", tok < 5000, f"正文={tok}")
check("V3.Level1<=200", l1 <= 200, f"L1={l1}")

print("=== V4: 示例自洽 ===")
ok_v4 = True
for ex in sorted(EXAMPLES.glob("*.md")):
    t = ex.read_text(encoding="utf-8")
    if "doc_type" not in t or not any(d in t for d in DOC_TYPES):
        ok_v4 = False
    if len(t.strip()) < 50:
        ok_v4 = False
check("V4.示例doc_type合法且非空", ok_v4)

print("=== V5: 完整性 ===")
sections = ["一、", "二、", "三、", "四、", "五、", "六、", "七、", "八、", "九、", "十、"]
missing_s = [s for s in sections if s not in body]
check("V5.十节骨架", not missing_s, f"缺失={missing_s}" if missing_s else "齐全")
refs_needed = ["metadata-spec.md", "integrity-spec.md", "citation-spec.md", "legacy-compat.md", "checklist.md"]
missing_r = [r for r in refs_needed if not (REFS / r).exists()]
check("V5.references5份", not missing_r, f"缺失={missing_r}" if missing_r else "齐全")
exs = sorted(p.name for p in EXAMPLES.glob("*.md"))
check("V5.examples3", set(exs) >= {"source-note.md", "summary.md", "analysis.md"}, str(exs))
empty = [str(p) for p in ROOT.rglob("*.md") if p.stat().st_size == 0]
check("V5.无空文件", not empty, str(empty) if empty else "ok")

print("\n=== 汇总 ===")
fails = [r for r in results if not r[1]]
print(f"共 {len(results)} 项，PASS {len(results) - len(fails)}，FAIL {len(fails)}")
sys.exit(1 if fails else 0)
