# Tasks: 新增会员折扣计算函数

- Ticket: b722cb77540f3a3a971a43c2ca907dd8（Issue #3）
- Specification: [spec.md](./spec.md)
- Plan: [plan.md](./plan.md)

## Tasks

Every task references at least one acceptance criterion and has a verifiable completion condition. Do not check a task until its verification has passed.

- [x] T-001 [AC-1, AC-2, AC-4] 创建 `spec.md`、`plan.md`、`tasks.md`
  - Change: `specs/member-discount-price-b722cb77540f/`
  - Verify: 三个文件存在并分别对照 `specs/_template/` 的结构包含所需章节
  - Result: passed — 三个文件已创建并对照模板结构填写完整。
- [x] T-002 [AC-1, AC-2] 在 `pricing.py` 中实现 `final_price(price, is_member)`
  - Change: `pricing.py`
  - Verify: `python -c "from pricing import final_price; print(final_price(100, False), final_price(100, True), final_price(15, True))"` 输出 `100 90.0 13.5`
  - Result: passed — 实际输出 `100 90.0 13.5`，退出码 0。
- [x] T-003 [AC-3] 新增 `unittest` 测试覆盖三种指定情况
  - Change: `tests/test_pricing.py`
  - Verify: `python -m unittest discover -s tests -v` 全部通过
  - Result: passed — 3 个测试全部 `ok`。
- [x] T-004 [AC-3, AC-4] 运行测试并记录实际命令与输出到 `tasks.md`
  - Change: `specs/member-discount-price-b722cb77540f/tasks.md`
  - Verify: 测试命令退出码为 0，`tasks.md` 记录实际结果和每条 AC 的证据
  - Result: passed — `python -m unittest discover -s tests -v` 输出 `Ran 3 tests in 0.000s` / `OK`，退出码 0；`python -m py_compile pricing.py tests/test_pricing.py` 退出码 0；`git diff --check` 退出码 0。
- [x] T-005 [AC-4, AC-5] 提交代码与 SDD 文件，推送分支，创建 PR，并在 Issue #3 回复 PR 链接
  - Change: git 分支 `agent/member-discount-price-b722cb77540f`、PR #4、Issue #3 评论
  - Verify: `gh pr view 4 --json body,files,state` 确认 PR 含 SDD 文件、描述含链接与测试结果且未合并；`gh issue view 3 --comments` 确认 PR 链接回复
  - Result: passed — PR #4（https://github.com/hdswyr2wgd-del/ss/pull/4）包含三个 SDD 文件，描述链接了它们并写明测试命令与实际结果，状态 OPEN 未合并；Issue #3 评论 https://github.com/hdswyr2wgd-del/ss/issues/3#issuecomment-7864115353 已回复 PR 链接。

## Acceptance verification

| Acceptance criterion | Evidence (command, test, output) | Status |
| --- | --- | --- |
| AC-1 | `python -c "from pricing import final_price; print(final_price(100, False))"` 输出 `100`；`tests/test_pricing.py::TestFinalPrice::test_regular_user_pays_full_price` 通过 | passed |
| AC-2 | `python -c "from pricing import final_price; print(final_price(100, True), final_price(15, True))"` 输出 `90.0 13.5`；`test_member_gets_10_percent_off`、`test_member_discount_keeps_decimal` 通过 | passed |
| AC-3 | `python -m unittest discover -s tests -v`：`Ran 3 tests in 0.000s`、`OK`，退出码 0 | passed |
| AC-4 | PR #4 包含 `specs/member-discount-price-b722cb77540f/{spec,plan,tasks}.md`；PR 描述链接三个文件并写明 `python -m unittest discover -s tests -v` 及实际结果 `Ran 3 tests in 0.000s` / `OK` | passed |
| AC-5 | PR #4（https://github.com/hdswyr2wgd-del/ss/pull/4）状态 OPEN；Issue #3 评论 https://github.com/hdswyr2wgd-del/ss/issues/3#issuecomment-7864115353 包含 PR 链接 | passed |
