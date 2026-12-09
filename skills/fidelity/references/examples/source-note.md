# 示例：`source-note`（原始资料）

```yaml
---
source: "https://example.com/article"
fetched_at: "2026-12-09T10:30:00+08:00"
extractor: "trafilatura (v1.6.0)"
content_sha256: "<实际计算，仅示例>"
doc_type: "source-note"
truncated: false
source_note:
---
```

## 说明

- `doc_type` 为 `source-note`，`source_note` 留空。
- 正文为直接从来源提取的原文，未经 AI 总结、转述、润色或翻译。
- 引用时须与可验证的原始内容**逐字一致**。
