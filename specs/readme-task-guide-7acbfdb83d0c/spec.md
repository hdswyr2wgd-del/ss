# Specification: 给 README 增加“如何提交任务”说明

- Ticket: 7acbfdb83d0c1f96ce4ce32bb8b6c00b
- Status: implemented
- Owner: readme-task-guide-7acbfdb83d0c worker

## 1. Problem and motivation

当前 `README.md` 只说明了本仓库采用 SDD 流程，没有告诉贡献者或任务提交者如何创建 Issue 来描述任务。Issue #1 要求在 README 中补充“如何提交任务”说明，方便后续按统一格式提交任务。

## 2. Goals

- 在 `README.md` 中新增“如何提交任务”小节，保留原有内容。
- 说明如何创建 Issue。
- 给出一个包含任务目标和验收条件的 Issue 示例。

## 3. Non-goals

- 不修改 `AGENTS.md` 或 SDD 模板。
- 不新增其他文档、脚本或 CI 配置。
- 不改变仓库现有英文内容的措辞。

## 4. Requirements

### Functional

- FR-1: `README.md` 原有内容（标题、SDD 说明、`AGENTS.md` 链接、模板说明）保持不变。
- FR-2: `README.md` 新增标题为“如何提交任务”的小节。
- FR-3: 该小节说明如何在 GitHub 创建 Issue。
- FR-4: 该小节给出包含“任务目标”和“验收条件”的示例。
- FR-5: 创建 Issue 的步骤中，读者先填写标题、描述（任务目标）和验收条件，最后一步才点击创建 Issue 按钮提交（PR #2 评审意见）。

### Non-functional and constraints

- NFR-1: 文档使用 Markdown，符合仓库现有 `README.md` 风格。
- NFR-2: 遵循仓库 `AGENTS.md` 的 SDD 流程，提交 `spec.md`、`plan.md`、`tasks.md`。

## 5. Acceptance criteria

- AC-1: 给定 `README.md`，原有 5 行内容全部保留。
- AC-2: 给定 `README.md`，文件中存在“如何提交任务”小节标题。
- AC-3: 该小节包含创建 Issue 的说明（入口与步骤）。
- AC-4: 该小节包含一个示例，示例中同时出现任务目标和验收条件。
- AC-5: 代码分支包含 `specs/readme-task-guide-7acbfdb83d0c/` 下的三个 SDD 文件，PR 描述链接这三个文件。
- AC-6: 创建 PR 后在 Issue #1 下回复 PR 链接。
- AC-7: 给定 `README.md` 中“如何提交任务”的编号步骤，填写标题、任务目标/描述和验收条件的步骤均排在“点击创建 Issue”步骤之前，最后一步是点击创建 Issue 按钮提交。

## 6. Edge cases and error handling

- 原有 README 内容必须逐字保留，新内容追加在文件末尾。
- 示例使用本 Issue 本身的任务说明，避免与仓库实际流程矛盾。

## 7. Open questions

- None
