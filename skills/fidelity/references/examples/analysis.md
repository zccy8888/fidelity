# 示例：`analysis`（分析，含冲突/时效处理）

```yaml
---
source: "https://example.com/article"
fetched_at: "2026-12-09T10:30:00+08:00"
extractor: "trafilatura (v1.6.0)"
content_sha256: "<实际计算，仅示例>"
doc_type: "analysis"
truncated: unknown
source_note:
  - "[[source-note-example]]"
  - "[[source-note-example-2]]"
---
```

## 说明

- `doc_type` 为 `analysis`，关联两份原始资料。
- **来源冲突处理**：来源 A 与来源 B 数据不一致时，**分别引用各自原文**，说明差异与时效，不得自行调和成单一"事实"。
- **未证实信息**：无法确认的内容明确标注 `unverified`，不写成结论。
- `truncated: unknown`：无法确认资料是否完整时使用，不默认填 `false`。
