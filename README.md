# Oh My Skills 🛠️

一个精心整理的 AI Agent Skills 集合，帮助你快速完成各种开发任务。

## 📖 简介

这个仓库包含了我在日常开发中常用的 AI Agent Skills（技能模块）。每个 skill 都是一个独立的指令集，可以被 AI 助手（如 Gemini、Claude 等）读取和执行，从而快速完成特定类型的任务。

## 📂 Skills 列表

### 🚀 [ApiKit](./ApiKit) - FastAPI 封装工具

**用途**：将 Python 函数或模块快速封装为标准化的 FastAPI RESTful API 服务

**适用场景**：
- ✅ 将现有 Python 函数/类封装为 HTTP API 接口
- ✅ 快速搭建带有日志追踪的 API 服务
- ✅ 生成标准化的 API 文档和调用示例
- ✅ 统一 API 响应格式和错误处理

**核心功能**：
- 标准项目结构自动生成
- 统一响应格式：`{success, message, data, request_id}`
- 基于 request_id 的完整日志链路追踪
- 自动生成 Swagger UI + API.md + 调用示例
- 参数验证、异常处理、类型注解

**使用方法**：
1. 让 AI 读取 `ApiKit/SKILL.md`
2. 提供你想要封装的 Python 代码
3. AI 会自动生成完整的 FastAPI 项目结构

**示例提示词**：
```
我有一个数据处理函数需要封装成 API，请阅读 ApiKit/SKILL.md 然后帮我封装。

函数如下：
def process_data(text: str, mode: str = "clean") -> dict:
    # 你的业务逻辑
    return {"result": cleaned_text}
```

---

### 🧐 [Code-reviewer](./Code-reviewer) - 代码审查与分析助手

**用途**：对代码库进行全面的代码审查、质量分析和改进建议

**适用场景**：
- ✅ 代码质量和规范性检查
- ✅ 项目架构和设计模式分析
- ✅ 性能瓶颈和安全漏洞扫描
- ✅ 获取重构建议和最佳实践指导

**核心功能**：
- 多维度代码分析（质量、架构、性能、安全）
- 自动生成结构化的审查报告
- 项目统计和复杂度分析
- 基于最佳实践的改进建议

**示例提示词**：
```
请阅读 Code-reviewer/SKILL.md，然后帮我分析当前项目的代码质量并给出改进建议。
```

---

## 🎯 如何使用 Skills

### 方法 1：直接让 AI 读取

```
请阅读 oh-my-skills/ApiKit/SKILL.md，然后按照里面的指令帮我 [具体需求]
```

### 方法 2：在 AI 配置中添加 Skills 路径

如果你的 AI 助手支持配置 skills 目录，将本仓库路径添加到配置中即可自动识别。

## 📁 Skill 结构规范

每个 skill 遵循以下标准结构：

```
SkillName/
├── SKILL.md              # 主指令文件（YAML frontmatter + 详细说明）
├── assets/               # 模板和脚本
│   ├── template_*.py
│   └── init_*.py
├── references/           # 参考文档
│   └── *.md
└── examples/             # 示例代码（可选）
    └── */
```

### SKILL.md 格式要求

```markdown
---
name: skill-name
description: 简短的一句话描述
---

# Skill 名称

## 使用场景
（说明何时使用此 skill）

## 核心目标
（说明这个 skill 要达成什么目标）

## 执行流程
（具体的步骤指令）

...
```

## 🤝 贡献指南

欢迎添加新的 skills！请确保：

1. ✅ 遵循标准的目录结构
2. ✅ SKILL.md 包含清晰的 YAML frontmatter
3. ✅ 提供必要的 references 和 assets
4. ✅ 更新本 README 的 Skills 列表

## 📝 开发计划

未来计划添加的 Skills：

- [ ] **DatabaseKit** - 数据库迁移和 ORM 生成工具
- [ ] **TestKit** - 自动化测试生成工具
- [ ] **DocKit** - 文档生成和格式化工具
- [ ] **DeployKit** - Docker 和部署配置生成工具

## 📄 许可证

MIT License

---

**💡 提示**：如果你也在使用 AI 助手进行开发，欢迎 Star ⭐ 和 Fork 本仓库，一起完善这个 Skills 集合！
