# EXTERNAL RECEIPT PACKAGE — 八条 Reconciled 残余的外部收讫请求包

> **性质**：外部审阅收讫请求（方法协议治理；**不是**已完成的外部收讫）。
> **日期**：2026-12-24 · **对应协议版本**：D-协议 v3.5 · **状态**：PENDING_EXTERNAL_RECEIPT。

## 1. 本包目的与边界

D-协议 v2.7–v3.3 已在内部书面声明并机器复核八条残余的存活/收口条款，但八条均维持 `level=L1`、`eligible_to_promote=false`，其中 `false := external_receipt_confirmed`。本包把这八条残余各压缩为一页 `receipt-request`，供外部审阅方逐条复核并**书面收讫**（v3.0 增补 `REQ-CUT-01`，v3.1 增补 `REQ-ADELIC-01`，v3.2 增补 `REQ-VALUATION-01`，v3.3 增补 `REQ-BALANCE-01`，原四条保持不变）。

**硬纪律**：本包提交时全部八条的 `external_receipt_confirmed = false`。审阅方未签字回传之前，任何条目不得写成 `fully closed`、`promotable` 或用于跨层推导。签名回传后须另立 `receipt-confirmed` 记录并更新 D-协议 §4 登记表，不得由本包自行翻真。

## 2. 收讫请求清单

| `residue_id` | 一页请求 | 条款 | 门禁脚本 / 回执 | `core_sha256` |
|---|---|---|---|---|
| `RESIDUE-ERR-01` | `receipt_requests/REQ-ERR-01.md` | §1.10 `COMPOSITION-STABILITY-ADMISSIBILITY` | `two_error_composition_probe.py` / `two_error_composition_results.json` | `28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d` |
| `RESIDUE-LOCAL-01` | `receipt_requests/REQ-LOCAL-01.md` | `LOCAL-PROTO-04`（D-协议 §4.3） | `local_proto_04_probe.py` / `local_proto_04_results.json` | `8ff3ea268c99e4bbc71957498974a8bfdfb7ab8785536864283327f9cebebc3e` |
| `RESIDUE-SPEC-01` | `receipt_requests/REQ-SPEC-01.md` | §1.11 `SPECTRAL-BUDGET-ADMISSIBILITY` | `spectral_budget_probe.py` / `spectral_budget_results.json` | `933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed` |
| `RESIDUE-NORM-02` | `receipt_requests/REQ-NORM-02.md` | `NORM-PROTO-03`（`03_mathematical_framework.md` §1.2） | `generalized_two_error_interface.py` / `generalized_two_error_results.json` | `7c6749f1a3ef9043971e87d30b838bc5a9e25006df907f10cb29d8804bde9b3a` |
| `RESIDUE-CUT-01` | `receipt_requests/REQ-CUT-01.md` | §1.12 `GL-INVARIANT-CUT-PRICING-ADMISSIBILITY` | `cut_pricing_probe.py` / `cut_pricing_results.json` | `e474e698a87edc5e30048f7e00950c44e935fc91bcabf4e68d275c63e9cffe4d` |
| `RESIDUE-ADELIC-01` | `receipt_requests/REQ-ADELIC-01.md` | §1.13 `ADELIC-HEIGHT-BUDGET-ADMISSIBILITY` | `adelic_height_probe.py` / `adelic_height_results.json` | `b09ddaaf407893f5209191bb90429d30140a1c6041b61485960ca3d5659519fa` |
| `RESIDUE-VALUATION-01` | `receipt_requests/REQ-VALUATION-01.md` | §1.14 `VALUATION-COHERENCE-ADMISSIBILITY` | `valuation_coherence_probe.py` / `valuation_coherence_results.json` | `53808d3d611d545a8f3847c3b809450954a792cf72492e2c3e8996c24a777924` |
| `RESIDUE-BALANCE-01` | `receipt_requests/REQ-BALANCE-01.md` | §1.15 `COINCIDENCE-BALANCE-ADMISSIBILITY` | `balance_budget_probe.py` / `balance_budget_results.json` | `85c76336cb49e3531583eccb8fc9e6f41bf92979dbc67f7cd0dbff8c481b6718` |

## 3. 排除项（本包不代收，禁止连带升级）

| `residue_id` | 当前状态 | 不纳入本包的原因 |
|---|---|---|
| `RESIDUE-ALPHA-03` | `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1 | 四项合取缺前置（$\delta_1$ 第一性导出、$\ell_c/\ell_P$ 与 $N_{nodes}$ 独立测定、不用目标 137 反解、外部收讫），见 `ALPHA_NORMALIZATION_AUDIT.md`；v3.4 已由 `ALPHA_PROTO_11.md` / §1.16 `alpha_derivation_gate()` 固化为机器门禁（当前 `BREAK`，不收口、不新增 `REQ-ALPHA-01.md`），`REQ-BALANCE-01` 亦不连带升级本项 |

## 4. 审阅执行步骤（可复跑）

```bash
python framework/external_receipt_probe.py --selftest
python framework/external_receipt_probe.py --verify-receipt framework/external_receipt_results.json
# 对每条请求独立复核门禁回执
python framework/two_error_composition_probe.py --verify-receipt framework/two_error_composition_results.json
python framework/local_proto_04_probe.py --verify-receipt framework/local_proto_04_results.json
python framework/spectral_budget_probe.py --verify-receipt framework/spectral_budget_results.json
python framework/generalized_two_error_interface.py --verify-receipt framework/generalized_two_error_results.json
python framework/cut_pricing_probe.py --verify-receipt framework/cut_pricing_results.json
python framework/adelic_height_probe.py --verify-receipt framework/adelic_height_results.json
python framework/valuation_coherence_probe.py --verify-receipt framework/valuation_coherence_results.json
python framework/balance_budget_probe.py --verify-receipt framework/balance_budget_results.json
```

完整性探针 `external_receipt_probe.py` 检查：8 份请求齐备、元数据字段完整、八条均未伪造收讫、引用回执的 `core_sha256` 与重新计算一致、门禁脚本与条款文档存在、必败句锚点与 D-协议 §4 一致、排除项未被夹带、外部回执签名栏为空；本包回执 `external_receipt_results.json` 的 `core_sha256 = c2df413c4217be4251809cf7b33c6fff997aa07120bf3296884922716b4e953e`（5/5 探针、14/14 自测；v3.3 由七条扩至八条）。另由治理台账探针 `governance_consistency_probe.py` 跨文件复核八条仍全为 `false`、排除项仅 `RESIDUE-ALPHA-03`（v3.5，5/5 探针、24/24 自测）。

## 5. 外部回执填写方式

每页末尾附 `外部收讫回执（由审阅方填写）` 表，含 `reviewer` / `date` / `decision(ACCEPT|REJECT)` / `comment` 四项空栏。审阅方签字回传后由维护方另立确认记录，并在 D-协议 §4.2/§4.3/§4.4 中把对应 `eligible_to_promote` 的条件句更新为已收讫；在此之前本包所有请求一律保持 `PENDING_EXTERNAL_RECEIPT`。
