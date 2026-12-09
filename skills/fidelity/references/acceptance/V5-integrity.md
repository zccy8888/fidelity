# 验收 V5：完整性（无规则丢失）

**目标**：SKILL.md 与 references 覆盖全部规则，无空文件、无遗漏。

**输入**：`skills/fidelity/SKILL.md` + `references/` 全部

**断言**：
- SKILL.md 十节骨架齐全（一至十节）；
- references/ 至少含 metadata/integrity/citation/legacy-compat/checklist 五份；
- examples/ 含 source-note/summary/analysis；
- 无空文件（>0 字节）；
- 原 SKILL.md 条目全部映射到新位置（对照表在 `docs/mapping.md`）。

**执行**：`scripts/validate_fidelity.py --v5`
