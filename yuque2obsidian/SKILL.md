---
name: yuque-to-obsidian
description: 专门用于修复语雀导出文档，将其转换为标准的 Obsidian 原生 Markdown 格式。
---

# 技能描述

当用户需要优化从语雀导出的笔记，或者处理包含 <code> 标签、非标准提示块的 Markdown 文件时，执行此技能。

# 执行步骤

1. **清理代码标签**：
   - 寻找 `<code>**内容**</code>` 结构，统一替换为行内代码格式 `` `内容` ``。
   - 寻找普通的 `<code>内容</code>`，替换为 `` `内容` ``。
2. **转换提示块 (Callouts)**：
   - 将语雀专有的 `:::info`, `:::warning`, `:::danger`, `:::tips` 分别转换为 Obsidian 的 `> [!info]`, `> [!warning]`, `> [!danger]`, `> [!tip]` 语法。
   - 确保删除块末尾多余的 `:::`。
3. **HTML 标签移除**：
   - 识别并删除文档中残留的 `<span>`, `<br>`, `<div>` 等 HTML 标签，确保输出纯净的 Markdown。
4. **输出规范**：
   - 保持文档原有的 Frontmatter（YAML 头）不变。
   - 修复加粗语法前后可能存在的异常空格。

# 示例

- 输入：<code>**const a = 1**</code>
- 输出：`const a = 1`

# 执行逻辑 (Execution Logic)

1. **优先执行脚本**：当用户请求处理文件夹时，请优先运行当前技能文件夹下的 `main.py`。
2. **命令格式**：`python3 {{SKILL_PATH}}/main.py {{TARGET_PATH}}`
3. **后置处理**：如果脚本处理后仍有残留的复杂 HTML，再调用大模型进行微调。

# 注意事项

- 脚本位于本地目录，请直接调用 Python 解释器执行。
- 处理完成后，向用户报告修复的文件数量。
