# Fidelity Skill

原文保真统一公共规则（Agent Skill）：区分原始内容与 AI 加工内容、来源追溯、逐字一致、完整性校验与版本保护。

适用于获取、提取、保存、引用、总结、翻译和分析外部资料（网页、PDF、文件、检索结果、OCR 等）。

## 这是什么

`fidelity` 是一个符合 Agent Skills 规范（SKILL.md + frontmatter + 渐进式披露）的技能，定义公共原文保真行为与新资料的元数据规范。它区分：

- **原始提取内容**（`source-note`）：直接从来源提取，未经 AI 总结、转述、润色或翻译。
- **AI 加工内容**（`summary` / `translation` / `analysis`）：对原始资料进行的摘要、翻译或分析。

加工内容**不得冒充原文**；引用原文必须与可验证的原始内容**逐字一致**。

## 安装

### 方式 A：Agent 技能目录

把 `skills/fidelity/` 复制到 Agent 的技能目录（如 `<agent-home>/profiles/<profile>/skills/fidelity/`），并在配置中启用自动加载：

```yaml
skills:
  auto_load:
    - fidelity
```

### 方式 B：技能分发

通过 Agent 的技能分发系统（Distribution）安装本技能，供所有已配置及未来新增 Profile 使用。

## 兼容性

- **Agent 版本**：需要支持 `skills.auto_load` 配置键（或等效的自动加载机制）。
- **格式**：符合 Agent Skills 规范——`SKILL.md`（frontmatter + 核心指令）+ `references/`（Level 3 按需加载）。
- **依赖**：无运行时依赖（规则为 Markdown；验收脚本仅用标准库）。

## 结构

```
skills/fidelity/
├── SKILL.md                  # Level 1 metadata + Level 2 核心指令
└── references/
    ├── metadata-spec.md      # 7 字段规范、doc_type 详表
    ├── integrity-spec.md     # SHA-256 计算与截断规则
    ├── citation-spec.md      # 引用与来源版本保护
    ├── legacy-compat.md      # 旧字段兼容策略
    ├── checklist.md          # 保存前后检查清单
    ├── examples/             # 示例（source-note / summary / analysis）
    └── acceptance/           # V1-V5 验收用例
```

## 验收

`scripts/validate_fidelity.py`（仅标准库）跑 V1-V5：

- V1 frontmatter 合法性
- V2 元数据 7 字段规范
- V3 token 预算（Level 2 < 5k tokens）
- V4 引用逐字一致
- V5 完整性（无规则丢失）

## 许可证

MIT
