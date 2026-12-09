# 示例：`summary`（摘要，需关联原始资料）

```yaml
---
source: "https://example.com/article"
fetched_at: "2026-12-09T10:30:00+08:00"
extractor: "trafilatura (v1.6.0)"
content_sha256: "<实际计算，仅示例>"
doc_type: "summary"
truncated: false
source_note:
  - "[[source-note-example]]"
---
```

## 说明

- `doc_type` 为 `summary`，`source_note` **必须关联至少一份原始资料**。
- 摘要**不得冒充**原文；引用原文仍须逐字一致。
- 原始资料尚不存在时，不得虚构链接。
