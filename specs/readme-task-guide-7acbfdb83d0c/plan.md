# Implementation Plan: 给 README 增加“如何提交任务”说明

- Ticket: 7acbfdb83d0c1f96ce4ce32bb8b6c00b
- Specification: [spec.md](./spec.md)
- Status: implemented

## 1. Approach

在 `README.md` 末尾追加一个 `## 如何提交任务` 小节。小节先说明通过 GitHub Issues 页面创建 Issue 的步骤，并列出提交时应包含的要素（任务目标、验收条件），再给出一个以本任务为例的完整示例。原有内容不改动，只做追加。按 PR #2 评审意见，步骤顺序调整为：先打开新建 Issue 页面并填写标题、任务目标和验收条件，最后一步再点击创建 Issue 按钮提交。

## 2. Alternatives considered

- 修改现有英文段落并混入中文说明：会改动原有内容，不符合“保留原有内容”的要求，未采用。
- 把说明放到单独的 `CONTRIBUTING.md`：Issue 明确要求在 `README.md` 中新增小节，未采用。

## 3. Design and affected files

| Path | Change |
| --- | --- |
| `README.md` | 末尾追加“如何提交任务”小节、创建 Issue 步骤与示例 |
| `specs/readme-task-guide-7acbfdb83d0c/spec.md` | 规格说明 |
| `specs/readme-task-guide-7acbfdb83d0c/plan.md` | 实施计划 |
| `specs/readme-task-guide-7acbfdb83d0c/tasks.md` | 任务与验证记录 |

## 4. Interfaces, data and compatibility

仅文档变更，无接口、数据或兼容性影响。

## 5. Test strategy

| Acceptance criterion | Verification (test or command) | Type |
| --- | --- | --- |
| AC-1 | `git diff` 确认原有行未删除或修改 | manual |
| AC-2 | 检查 `README.md` 包含 `## 如何提交任务` | manual |
| AC-3 | 检查小节包含 Issues 创建入口与步骤 | manual |
| AC-4 | 检查示例包含“任务目标”和“验收条件” | manual |
| AC-5 | 检查三个 SDD 文件存在且 PR 描述链接它们 | manual |
| AC-6 | `gh issue view 1 --comments` 检查回复中包含 PR 链接 | manual |
| AC-7 | 检查 `README.md` 步骤顺序：填写标题/任务目标/验收条件在前，点击创建 Issue 按钮为最后一步 | manual |

## 6. Risks and mitigations

- 改动误删原有 README 内容 -> 使用追加方式编辑，并通过 `git diff` 核对。
- 示例中的链接或命令失效 -> 使用仓库 Issues 新建页面地址与现有 SDD 流程。

## 7. Verification commands

```text
git diff -- README.md
git status --short
```

## 8. Decisions and deviations

- 新小节正文使用中文以匹配 Issue 请求与小节标题；原有英文内容保持不变。
- 按 PR #2 评审意见调整步骤顺序：新建 Issue 页面入口放在第 1 步，“点击创建 Issue”放在最后一步。
- 评审人 hdswyr2wgd-del 按交付要求计入 PR 分支各提交的 Co-authored-by。
