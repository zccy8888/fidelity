# 验收 V2：元数据 7 字段规范

**目标**：示例与规范使用统一的 7 字段名。

**输入**：`references/examples/*.md` + `references/metadata-spec.md`

**断言**：
- 每个示例含 `source`/`fetched_at`/`extractor`/`content_sha256`/`doc_type`/`truncated`/`source_note` 七字段；
- `doc_type` 属于四种合法类型；
- `metadata-spec.md` 不含禁用错误字段名。

**执行**：`scripts/validate_fidelity.py --v2`
