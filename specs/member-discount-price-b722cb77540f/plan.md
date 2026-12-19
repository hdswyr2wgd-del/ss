# Implementation Plan: 新增会员折扣计算函数

- Ticket: b722cb77540f3a3a971a43c2ca907dd8（Issue #3）
- Specification: [spec.md](./spec.md)
- Status: implemented

## 1. Approach

新建 `pricing.py`，实现 `final_price(price, is_member)`：

- `is_member` 为假：直接 `return price`，普通用户按原价付款。
- `is_member` 为真：`return price * 9 / 10`，用整数乘法后做真除法，得到九折金额且不取整。

新建 `tests/test_pricing.py`，用标准库 `unittest.TestCase` 编写三个测试方法，分别对应 Issue 要求的三种情况，并以 `python -m unittest discover -s tests -v` 运行。

## 2. Alternatives considered

- 使用 `price * 0.9`：浮点字面量 0.9 不能精确表示；`price * 9 / 10` 先做整数乘法再做除法，对题目用例（100、15）结果精确且语义清晰，因此采用后者。
- 使用 `round` 或 `int` 取整：Issue 明确要求“不取整”，不采用。
- 在 `pricing.py` 中做输入校验或异常处理：Issue 未要求，超出范围，不采用。

## 3. Design and affected files

| Path | Change |
| --- | --- |
| `pricing.py` | 新增 `final_price(price, is_member)` |
| `tests/test_pricing.py` | 新增 `unittest` 测试，覆盖三种指定情况 |
| `specs/member-discount-price-b722cb77540f/spec.md` | 规格说明 |
| `specs/member-discount-price-b722cb77540f/plan.md` | 实施计划 |
| `specs/member-discount-price-b722cb77540f/tasks.md` | 任务与验证记录 |

## 4. Interfaces, data and compatibility

新增公开函数 `final_price(price, is_member)`：`price` 为整数元，`is_member` 为布尔值；普通用户返回原价（整数），会员返回九折后的数值（不取整）。仓库此前没有 `pricing.py` 或调用方，不存在兼容性影响。

## 5. Test strategy

| Acceptance criterion | Verification (test or command) | Type |
| --- | --- | --- |
| AC-1 | `tests/test_pricing.py::TestFinalPrice::test_regular_user_pays_full_price` 断言 `final_price(100, False) == 100` | automated |
| AC-2 | `tests/test_pricing.py::TestFinalPrice::test_member_gets_10_percent_off` 断言 `final_price(100, True) == 90`；`test_member_discount_keeps_decimal` 断言 `final_price(15, True) == 13.5` | automated |
| AC-3 | `python -m unittest discover -s tests -v` 全部通过 | automated |
| AC-4 | 检查三个 SDD 文件存在且已被 git 跟踪；`gh pr view <n> --json body,files` 确认描述链接与测试证据 | manual |
| AC-5 | `gh pr view <n> --json state,url` 与 `gh issue view 3 --comments` 确认 PR 未合并且 Issue 有 PR 链接回复 | manual |

## 6. Risks and mitigations

- 浮点表示误差导致结果偏差 -> 使用 `price * 9 / 10`，并用题目给定的 100、15 精确断言。
- 测试未被自动发现 -> 测试文件命名为 `test_pricing.py` 并放在 `tests/` 下，用 `unittest discover -s tests` 验证。
- SDD 文件遗漏或与代码不同步 -> 在同一分支提交并核对 `git ls-files` 与 PR 文件列表。

## 7. Verification commands

```text
python -m unittest discover -s tests -v
git diff --check
git status --short
```

## 8. Decisions and deviations

- 普通用户直接返回传入的 `price`；会员用 `price * 9 / 10` 计算，不取整。
- 不添加输入校验，保持与 Issue 范围一致。
