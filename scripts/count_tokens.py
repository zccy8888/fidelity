#!/usr/bin/env python3
"""估算 SKILL.md 正文 token 数（仅标准库，cl100k 启发式近似）。

方法说明：CJK 字符约 1 token/字；非 CJK 按 UTF-8 bytes/4（取整）。
这是 cl100k 启发式近似，**不是精确 tokenizer**；用于对照 Agent Skills
官方 Level 2 指令 < 5k tokens 的预算。
"""
import re, sys, pathlib

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]")

def split_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    m = re.search(r"\n---\s*\n", text[3:])
    if not m:
        return {}, text
    yaml_part = text[3 : m.start() + 3]
    body = text[m.end() + 3 :]
    fm = {}
    for line in yaml_part.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, body

def estimate_tokens(text: str) -> int:
    if not text:
        return 0
    if text.isascii():
        return (len(text) + 3) // 4
    stripped = CJK_RE.sub("", text)
    dense = len(text) - len(stripped)
    return dense + (len(stripped.encode("utf-8", "replace")) + 3) // 4

def main():
    p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skills/fidelity/SKILL.md")
    text = p.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    print(f"文件: {p}")
    print(f"frontmatter 键: {list(fm.keys())}")
    print(f"正文 token: {estimate_tokens(body)}")
    print(f"Level1(name+description) token: {estimate_tokens(fm.get('name','') + ' ' + fm.get('description',''))}")
    print("方法: cl100k 启发式近似（CJK ~1 token/字，非 CJK UTF-8 bytes/4）；非精确 tokenizer")

if __name__ == "__main__":
    main()
