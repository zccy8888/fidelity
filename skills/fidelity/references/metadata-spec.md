# 元数据字段规范（Level 3 参考）

本文件是 `fidelity` 技能的 Level 3 参考资料，承载 7 字段规范的约束细节与示例。核心字段名与必填要求见 `SKILL.md` 第三节。

## 1. 字段完整示例

```yaml
---
source: "https://example.com/article"
fetched_at: "2026-12-09T10:30:00+08:00"
extractor: "trafilatura"
content_sha256: "实际计算的SHA-256"
doc_type: "source-note"
truncated: false
source_note:
---
```

## 2. 字段约束

- `source`：记录真实来源 URL；未知时留空，**不得编造**。
- `fetched_at`：记录实际获取时间（ISO-8601）；未知时留空。
- `extractor`：记录实际使用的工具（含可获得的版本信息）；未知时留空。
- `content_sha256`：必须根据实际保存的正文计算；无法计算时留空，**不得伪造**。
- `doc_type`：必填，必须属于规定的四种类型（`source-note`/`summary`/`translation`/`analysis`）。
- `truncated`：允许 `true`、`false`、`unknown`。
- `source_note`：记录原始资料的内部链接或链接列表。

未知字段不得随意填入猜测值。对于允许留空的字段，使用 YAML 空值。

## 3. `source_note` 约束

- `source-note` 的 `source_note` **留空**。
- `summary`、`translation`、`analysis` **必须关联至少一份原始资料**。
- 多份原始资料可以使用列表。
- 原始资料尚不存在时，**不得虚构链接**；必须先保存原始资料，或者明确标记关联缺失并报告。
- 加工资料**不得覆盖**原始资料。

## 4. `doc_type` 判定要点

| 类型 | 判定 | 典型场景 |
|---|---|---|
| `source-note` | 直接从来源提取，未经 AI 总结/转述/润色/翻译 | 网页解析、PDF 文本提取、OCR、文件解析（需说明工具与限制） |
| `summary` | 对原始资料进行摘要、压缩或归纳 | 阅读笔记、要点摘要 |
| `translation` | 对原始资料进行语言转换 | 翻译稿（需关联原文） |
| `analysis` | 对原始资料进行解释、评价、推理或综合分析 | 评论、对比分析、可行性判断 |

**关键区分**：提取结果可以标记为 `source-note`，但必须说明提取工具和已知限制；**经过 AI 改写的文本不得继续标记为 `source-note`**。
