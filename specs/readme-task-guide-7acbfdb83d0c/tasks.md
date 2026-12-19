# Tasks: 给 README 增加“如何提交任务”说明

- Ticket: 7acbfdb83d0c1f96ce4ce32bb8b6c00b
- Specification: [spec.md](./spec.md)
- Plan: [plan.md](./plan.md)

## Tasks

Every task references at least one acceptance criterion and has a verifiable completion condition. Do not check a task until its verification has passed.

- [x] T-001 [AC-2, AC-3, AC-4] 在 `README.md` 末尾追加“如何提交任务”小节，包含创建 Issue 步骤和带任务目标、验收条件的示例
  - Change: `README.md`
  - Verify: `git diff -- README.md` 核对新增内容且原有内容未被改动
  - Result: passed — diff 仅新增第 6-28 行；`grep` 命中 `## 如何提交任务`、`issues/new`、`**任务目标**`、`**验收条件**`。
- [x] T-002 [AC-1] 核对原有 README 内容未变更
  - Change: `README.md`
  - Verify: `git diff -- README.md` 仅显示新增行
  - Result: passed — diff 无删除或修改行，原有 5 行逐字保留。
- [x] T-003 [AC-5, AC-6] 提交 SDD 文件与改动，创建 PR 并在 Issue #1 回复 PR 链接
  - Change: `specs/readme-task-guide-7acbfdb83d0c/`、PR #2、Issue #1 评论
  - Verify: `gh pr view 2 --json files,body` 与 `gh issue view 1 --comments`
  - Result: passed — PR #2 包含三个 SDD 文件且描述已链接；Issue #1 评论 https://github.com/hdswyr2wgd-del/ss/issues/1#issuecomment-7863380701 已回复 PR 链接。
- [x] T-004 [AC-7] 按 PR #2 评审意见调整“如何提交任务”步骤顺序，将点击创建 Issue 移到最后一步
  - Change: `README.md`
  - Verify: 检查 `README.md` 步骤顺序并用 `git diff` 核对
  - Result: passed — 第 11 步打开 New issue 页面，第 12-14 步填写标题/任务目标/验收条件，第 15 步“点击 **创建 Issue** 按钮提交”；原有内容未改动。

## Acceptance verification

| Acceptance criterion | Evidence (command, test, output) | Status |
| --- | --- | --- |
| AC-1 | `git diff -- README.md`：仅 `+` 新增行，无 `-` 行 | passed |
| AC-2 | `grep '## 如何提交任务' README.md`：第 7 行命中 | passed |
| AC-3 | `README.md` 第 9-15 行：GitHub Issues 创建步骤及 `issues/new` 链接 | passed |
| AC-4 | `README.md` 第 20-28 行：示例含“任务目标”和“验收条件” | passed |
| AC-5 | `gh pr view 2 --json files,body`：文件含 `specs/readme-task-guide-7acbfdb83d0c/{spec,plan,tasks}.md`，PR 描述链接三文件 | passed |
| AC-6 | `gh issue view 1 --comments`：评论 7863380701 包含 https://github.com/hdswyr2wgd-del/ss/pull/2 | passed |
| AC-7 | `README.md` 第 11-15 行：填写标题（12）、任务目标（12）、验收条件（13）均在第 15 行“点击 **创建 Issue** 按钮提交”之前 | passed |
