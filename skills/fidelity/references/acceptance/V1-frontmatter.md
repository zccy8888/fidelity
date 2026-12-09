# 验收 V1：frontmatter 合法性

**目标**：SKILL.md 的 frontmatter 可被解析且字段合法。

**输入**：`skills/fidelity/SKILL.md`

**断言**：
- 以 `---` 开头且有结束 `---`；
- `name` 存在且非空；
- `description` 存在且非空（含 Use when 引导）；
- `version` 存在；
- `metadata.hermes.tags` 存在。

**执行**：`scripts/validate_fidelity.py --v1`
