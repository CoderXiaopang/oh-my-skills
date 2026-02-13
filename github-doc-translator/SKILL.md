---
name: github-doc-translator
description: 用于翻译 GitHub 仓库文档为中文，并生成渐进式学习指南。当用户提供 GitHub 仓库链接并要求翻译文档、学习某个库、或生成中文教程时使用此 skill。
---

# GitHub 文档翻译与学习助手

本 skill 帮助用户系统地翻译 GitHub 仓库的文档，并创建渐进式学习路径。

## 核心功能

1. **文档发现与分析** - 识别仓库中的关键文档（README, docs/, wiki等）
2. **智能翻译** - 保留代码块、技术术语、格式的高质量中文翻译
3. **学习路径生成** - 创建从入门到精通的学习计划
4. **实践示例** - 为每个概念提供代码示例和练习

## 使用场景

触发此 skill 的典型请求：
- "帮我翻译这个 GitHub 仓库的文档"
- "我想学习 [library]，帮我做个中文学习指南"
- "把这个库的 README 翻译成中文"
- "生成这个项目的中文教程"

## 工作流程

### 第一步：仓库分析

当用户提供 GitHub URL 时：

1. **获取仓库信息**
   ```bash
   # 克隆或获取仓库结构
   git clone <repo_url> --depth 1
   # 或使用 GitHub API 获取文件树
   ```

2. **识别文档结构**
   查找以下位置的文档：
   - README.md / README.rst
   - docs/ 或 documentation/ 目录
   - wiki 链接
   - CONTRIBUTING.md, INSTALL.md 等
   - examples/ 目录中的示例代码

3. **优先级排序**
   按重要性排序文档：
   - 必读：README, Getting Started, Installation
   - 核心：API Reference, Core Concepts
   - 进阶：Advanced Topics, Architecture
   - 补充：Contributing, Changelog

### 第二步：文档翻译

**翻译原则**：
- 保持代码块原样（不翻译代码）
- 保留技术术语的英文（必要时添加中文注释）
- 维持原文档的格式和结构
- 翻译自然流畅，符合中文表达习惯

**翻译流程**：

```python
# 对每个文档文件：
for doc_file in prioritized_docs:
    # 1. 读取原文
    content = read_file(doc_file)
    
    # 2. 分段翻译（避免丢失上下文）
    sections = split_into_sections(content)
    
    # 3. 翻译每个部分
    translated_sections = []
    for section in sections:
        translated = translate_section(
            section,
            preserve_code=True,
            preserve_links=True,
            preserve_formatting=True
        )
        translated_sections.append(translated)
    
    # 4. 生成双语对照版本（可选）
    bilingual_doc = create_bilingual_version(content, translated_sections)
    
    # 5. 保存翻译结果
    save_translation(doc_file, translated_sections, bilingual_doc)
```

**保留的元素**：
- 代码块：\`\`\`language ... \`\`\`
- 行内代码：\`code\`
- URL 和链接
- 文件路径
- 命令行指令
- API 端点
- 环境变量名

**翻译映射**：
常见技术术语保持英文或添加注释：
- Repository (仓库)
- Clone (克隆)
- Commit (提交)
- Branch (分支)
- API (应用程序接口)
- Framework (框架)
- Library (库)
- Function (函数)
- Class (类)

### 第三步：生成学习指南

创建结构化的学习路径：

#### 3.1 学习路径大纲

```markdown
# [项目名称] 中文学习指南

## 📚 学习路径总览

### 难度级别
- 🟢 入门级：适合初学者
- 🟡 中级：需要一定基础
- 🔴 高级：需要深入理解

### 预计学习时间
- 快速入门：2-4 小时
- 基础掌握：1-2 周
- 精通使用：1-3 个月

### 前置知识
列出需要的背景知识

## 🎯 学习阶段

### 阶段一：快速开始（第 1-3 天）
### 阶段二：核心概念（第 4-10 天）
### 阶段三：实战应用（第 11-21 天）
### 阶段四：高级主题（第 22-30 天）
```

#### 3.2 每个阶段的详细内容

为每个学习阶段创建：

**1. 学习目标**
```markdown
### 阶段一：快速开始

#### 🎯 本阶段目标
- 能够成功安装和运行项目
- 理解项目的基本用途
- 运行第一个示例程序
- 了解核心概念的概览

#### ⏱️ 预计时间：3-5 小时
```

**2. 理论讲解**
```markdown
#### 📖 核心概念

##### 概念一：[概念名称]
- **定义**：用简单的中文解释
- **为什么重要**：说明其在项目中的作用
- **类比**：用生活中的例子帮助理解
```

**3. 代码示例**
```markdown
#### 💻 代码示例

##### 示例 1：Hello World

**目标**：理解基本用法

\`\`\`python
# 示例代码（带详细中文注释）
from library import Module

# 1. 初始化模块
module = Module()

# 2. 执行基本操作
result = module.do_something()

# 3. 查看结果
print(result)
\`\`\`

**代码解释**：
1. 第 1 行：导入所需模块...
2. 第 4 行：创建模块实例...
3. ...

**运行结果**：
\`\`\`
预期输出...
\`\`\`

**常见错误**：
- 错误 1：[错误信息] → 解决方法
- 错误 2：[错误信息] → 解决方法
```

**4. 动手练习**
```markdown
#### ✏️ 动手练习

##### 练习 1：修改示例
**任务**：在上面的示例基础上，尝试...

**提示**：
- 提示 1...
- 提示 2...

**参考答案**：
<details>
<summary>点击查看答案</summary>

\`\`\`python
# 参考实现
...
\`\`\`

</details>

##### 练习 2：独立实现
**任务描述**：...
**要求**：...
**测试方法**：...
```

**5. 知识检查**
```markdown
#### ✅ 知识检查

完成以下检查，确保掌握本阶段内容：

- [ ] 能够独立安装项目
- [ ] 理解核心概念 A 的含义
- [ ] 能够运行并修改基础示例
- [ ] 完成所有动手练习
- [ ] 能够解释概念 B 与概念 C 的区别
```

#### 3.3 附加资源

```markdown
## 📚 补充资源

### 官方文档链接
- [原始英文文档](url) - 对照学习
- [API 参考](url)
- [变更日志](url)

### 中文翻译文档
- [README 中文版](path/to/translated/README.md)
- [快速开始指南中文版](path/to/translated/getting-started.md)
- [API 文档中文版](path/to/translated/api.md)

### 推荐学习资源
- 相关教程
- 视频讲解
- 社区讨论

### 常见问题（FAQ）
从官方 issues 和讨论中提取常见问题和答案
```

### 第四步：创建示例项目

生成一个完整的示例项目，帮助用户实践：

```markdown
## 🚀 实战项目：[项目名称]

### 项目概述
创建一个实际应用，综合运用所学知识

### 项目需求
1. 功能需求 1
2. 功能需求 2
3. ...

### 实现步骤

#### 步骤 1：项目初始化
\`\`\`bash
# 创建项目目录
mkdir my-project
cd my-project

# 初始化...
\`\`\`

#### 步骤 2：实现核心功能
\`\`\`python
# 带详细注释的完整代码
...
\`\`\`

#### 步骤 3：测试与优化
...

### 完整代码
提供可运行的完整项目代码

### 扩展挑战
- 挑战 1：添加功能 X
- 挑战 2：优化性能
- 挑战 3：处理边界情况
```

## 输出格式

生成以下文件结构：

```
github-repo-name-chinese/
├── README-CN.md                          # 中文版 README
├── 学习指南.md                           # 主学习指南
├── docs-cn/                              # 翻译的文档目录
│   ├── 快速开始.md
│   ├── 安装指南.md
│   ├── API参考.md
│   ├── 核心概念/
│   │   ├── 概念1.md
│   │   └── 概念2.md
│   └── 高级主题/
│       ├── 主题1.md
│       └── 主题2.md
├── 示例代码/                             # 示例和练习
│   ├── 01-入门示例/
│   │   ├── hello_world.py
│   │   ├── README.md
│   │   └── 练习.md
│   ├── 02-核心功能/
│   │   └── ...
│   └── 03-实战项目/
│       ├── 项目说明.md
│       ├── 完整代码.py
│       └── 扩展挑战.md
└── 双语对照/                             # 可选的双语版本
    ├── README-bilingual.md
    └── ...
```

## 实现细节

### 使用的工具

1. **获取仓库内容**
   ```bash
   # 方法 1：克隆仓库
   git clone <repo_url> --depth 1 /tmp/repo
   
   # 方法 2：使用 GitHub API
   curl -H "Accept: application/vnd.github.v3+json" \
        https://api.github.com/repos/<owner>/<repo>/contents/
   ```

2. **文档解析**
   - 使用 markdown 解析器识别结构
   - 提取代码块、链接、图片
   - 保持格式层次

3. **翻译处理**
   ```python
   def translate_markdown(content):
       # 1. 解析 markdown 结构
       parsed = parse_markdown(content)
       
       # 2. 分离代码和文本
       text_parts = extract_text_parts(parsed)
       code_parts = extract_code_parts(parsed)
       
       # 3. 翻译文本部分
       translated_text = translate_text(
           text_parts,
           source_lang="en",
           target_lang="zh-CN",
           preserve_technical_terms=True
       )
       
       # 4. 重组文档
       return reconstruct_markdown(
           translated_text,
           code_parts,
           original_structure=parsed
       )
   ```

### 质量控制

- ✅ 验证所有链接仍然有效
- ✅ 确保代码块语法正确
- ✅ 检查格式一致性
- ✅ 验证术语翻译一致性
- ✅ 确保示例代码可运行

### 交互流程

1. **用户提供仓库**
   ```
   用户："帮我翻译 https://github.com/user/repo 的文档"
   ```

2. **分析并确认**
   ```
   助手：
   "我找到了以下文档：
   - README.md (核心介绍)
   - docs/getting-started.md (入门指南)
   - docs/api-reference.md (API 参考)
   - wiki 页面 (5 个主题)
   
   我将：
   1. 翻译所有核心文档
   2. 创建 4 个阶段的学习指南
   3. 生成 10+ 个代码示例
   
   预计需要 5-10 分钟。是否继续？"
   ```

3. **执行并报告**
   显示进度，完成后提供下载链接

## 特殊处理

### 不同类型的仓库

**1. 框架/库**
- 重点：API 文档、使用示例
- 学习路径：安装 → 基础用法 → 高级特性

**2. 工具/应用**
- 重点：用户指南、配置说明
- 学习路径：安装 → 配置 → 使用场景

**3. 算法/理论**
- 重点：原理解释、数学公式
- 学习路径：理论基础 → 实现细节 → 应用场景

### 多语言支持

如果仓库包含多种编程语言：
- 在示例中提供所有语言的版本
- 标注每种语言的特殊注意事项
- 提供语言选择指南

## 错误处理

- 仓库不存在或私有 → 提示用户检查 URL
- 文档太大 → 分批处理或请求用户指定核心文档
- API 限制 → 使用本地克隆方式
- 翻译失败 → 保留原文并标注

## 最佳实践

1. **保持更新**：建议用户定期检查原仓库更新
2. **贡献回馈**：鼓励用户将翻译贡献回原项目
3. **技术术语**：维护一个术语对照表
4. **社区资源**：链接到中文社区讨论

## 示例输出预览

当用户请求翻译某个流行库时，输出示例见 `examples/` 目录：
- `examples/fastapi-translation/` - FastAPI 翻译示例
- `examples/pytorch-learning-guide/` - PyTorch 学习指南示例
- `examples/react-bilingual-docs/` - React 双语文档示例
