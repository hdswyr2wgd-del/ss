# SS

This repository uses **Spec-Driven Development (SDD)**: a specification, an implementation plan and a task list come before production code changes.

Coding agents must follow [AGENTS.md](AGENTS.md). Ticket templates live in `specs/_template/`.

## 如何提交任务

通过 GitHub Issues 提交任务：

1. 打开仓库的 [New issue](https://github.com/hdswyr2wgd-del/ss/issues/new) 页面。
2. 填写标题，并在描述中写明**任务目标**（要解决什么问题、期望达成什么结果）。
3. 列出可检查的**验收条件**，让完成标准可以直接验证。
4. 如有需要，补充范围说明（需要改动或明确不需要改动的内容）。
5. 点击 **创建 Issue** 按钮提交。

创建后由维护者确认，并按 [AGENTS.md](AGENTS.md) 中的 SDD 流程处理。

### 示例

**标题**：给 README 增加“如何提交任务”说明

**任务目标**：在 `README.md` 中新增“如何提交任务”小节，写明如何创建 Issue，并给出一个包含任务目标和验收条件的示例；保留原有内容。

**验收条件**：

- `README.md` 新增“如何提交任务”小节，原有内容保持不变。
- 小节中写明创建 Issue 的方法，并给出包含任务目标和验收条件的示例。
- 通过 PR 提交改动，并在对应 Issue 下回复 PR 链接。
