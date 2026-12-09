# 原 SKILL.md 条目 → 新文件位置对照表（无规则丢失）

| 原条目（v1.1.0 生产版） | 新位置（公开版 v2.0.0） | 说明 |
|---|---|---|
| frontmatter（name/description/version/metadata） | `skills/fidelity/SKILL.md` frontmatter | 增加 Use when 引导、version 2.0.0 |
| 一、规则定位与生效范围 | `SKILL.md` 一 | 精简为 3 条核心 |
| 二、2.1 文档类型 | `SKILL.md` 二 2.1 | 四类型核心，详表移 metadata-spec |
| 二、2.2 原始资料规则 | `SKILL.md` 二 2.2 | 7 条规则全保留 |
| 二、2.3 提取与加工区别 | `SKILL.md` 二 2.3 | 全保留 |
| 三、唯一元数据字段规范 | `SKILL.md` 三 + `references/metadata-spec.md` | 7 字段名核心；约束/示例移 L3 |
| 四、正文完整性与 SHA-256 | `SKILL.md` 四（核心一句）+ `references/integrity-spec.md` | 计算范围/实现移 L3 |
| 五、截断与完整性状态 | `SKILL.md` 五（3 态核心）+ `references/integrity-spec.md` | 说明要求/原因移 L3 |
| 六、原文引用与验证 | `SKILL.md` 六（6 条核心）+ `references/citation-spec.md` | 子串匹配/OCR 细节移 L3 |
| 七、来源版本保护 | `SKILL.md` 七（6 条核心） | 全保留 |
| 八、旧资料兼容策略 | `SKILL.md` 八（核心一句）+ `references/legacy-compat.md` | 详细清单移 L3 |
| 九、保存前后检查清单 | `SKILL.md` 九（核心一句）+ `references/checklist.md` | 完整清单移 L3 |
| 十、生效范围 | `SKILL.md` 十 | 全保留 |
| （新增）示例 | `references/examples/`（source-note/summary/analysis） | 新增可复现示例 |
| （新增）验收用例 | `references/acceptance/`（V1-V5） | 新增可复现验收 |

**结论**：原 v1.1.0 十节全部映射到公开版，无规则丢失。核心规则（doc_type、7 字段、truncated、引用逐字、版本保护）保留在 Level 2；实现细节与清单移至 Level 3（按需加载）。
