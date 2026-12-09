# 验收 V3：token 预算

**目标**：Level 2 核心指令低于官方 5k tokens 上限。

**输入**：`skills/fidelity/SKILL.md`（正文，frontmatter 之后）

**断言**：
- 正文 token 数 < 5000；
- Level 1（name+description）≤ 200 tokens。

**方法**：`scripts/count_tokens.py`（标准库近似，cl100k 启发式；注明近似，非精确 tokenizer）。

**执行**：`scripts/validate_fidelity.py --v3`
