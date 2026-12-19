# Specification: 新增会员折扣计算函数

- Ticket: b722cb77540f3a3a971a43c2ca907dd8（Issue #3）
- Status: implemented
- Owner: member-discount-price-b722cb77540f worker

## 1. Problem and motivation

仓库目前没有价格计算模块，Issue #3 需要在 `pricing.py` 中新增会员折扣计算函数，使普通用户和会员可以按各自规则计算应付金额。普通用户按原价付款，会员享九折优惠，结果不取整。

## 2. Goals

- 在 `pricing.py` 中提供 `final_price(price, is_member)`。
- 普通用户返回原价，会员返回九折后的金额且不取整。
- 使用 Python 自带的 `unittest` 覆盖 Issue 指定的三种情况并通过测试。

## 3. Non-goals

- 不实现价格校验、负数处理或非整数金额处理（Issue 只约定 `price` 为整数元）。
- 不实现其他折扣、舍入策略、货币格式化或命令行入口。
- 不修改现有 README、SDD 模板或无关文件。
- 不合并 PR；等待 Issue 作者审核后由人工合并。

## 4. Requirements

### Functional

- FR-1: `pricing.py` 定义函数 `final_price(price, is_member)`。
- FR-2: 当 `is_member` 为假时，返回原价 `price`。
- FR-3: 当 `is_member` 为真时，返回九折金额 `price * 9 / 10`，不取整。
- FR-4: 使用 Python 标准库 `unittest` 编写测试，覆盖：
  - 普通用户，原价 100 元，结果为 100 元；
  - 会员，原价 100 元，结果为 90 元；
  - 会员，原价 15 元，结果为 13.5 元。
- FR-5: 按 `AGENTS.md` 提交 `specs/member-discount-price-b722cb77540f/` 下的 `spec.md`、`plan.md`、`tasks.md`，并在 PR 描述中链接它们、写明测试命令和实际结果。
- FR-6: 创建 PR 后在 Issue #3 下回复 PR 链接。

### Non-functional and constraints

- NFR-1: 仅依赖 Python 标准库，兼容当前环境 Python 3.13。
- NFR-2: 遵循仓库 `AGENTS.md` 的 SDD 流程，SDD 文件与代码在同一分支提交。
- NFR-3: 改动保持最小范围，不引入无关重构或格式改动。

## 5. Acceptance criteria

- AC-1: 给定 `pricing.py`，存在函数 `final_price(price, is_member)`；调用 `final_price(100, False)` 返回 `100`。
- AC-2: 调用 `final_price(100, True)` 返回 `90`，调用 `final_price(15, True)` 返回 `13.5`，均不取整。
- AC-3: 仓库中存在基于 `unittest` 的测试文件覆盖上述三种情况；运行 `python -m unittest discover -s tests -v` 全部通过。
- AC-4: 分支包含 `specs/member-discount-price-b722cb77540f/{spec,plan,tasks}.md`，PR 描述链接这三个文件，并写明实际执行的测试命令与结果。
- AC-5: PR 已创建，且 Issue #3 下有包含该 PR 链接的回复；PR 保持未合并，等待审核。

## 6. Edge cases and error handling

- 会员金额不取整：15 元九折为 13.5 元，不得四舍五入或截断为整数。
- 普通用户原样返回 `price`（不改变其数值）。
- 非整数 `price`、负数 `price` 以及非布尔 `is_member` 的输入校验不在本 Issue 范围内。

## 7. Open questions

- None
