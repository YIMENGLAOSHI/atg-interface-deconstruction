# 20 · CUT-PROTO-07：GL-不变任意 d 三公理定价与三点载荷（v3.0）

> **日期**：2026-12-24 · **上游提交**：TOE-SYLVA `84cb8ed4` · **残余裁决**：`RESIDUE-CUT-01 → Reconciled(CUT-PROTO-07 内部三项已书面声明)` / L1，`receiptConfirmed=false`、`eligible_to_promote=false`。

## 1. 完成的三项内部解锁条件

按 `ATG_AXIOM_CHECK.md` §5 与交接文档 §5 P1，在 `protocol/CUT_PROTO_07.md` + `protocol/cut_pricing_probe.py` 中落实：

1. **`gl_invariant_any_d_pricing_declared`**：向量价格 $W_\mu(T)=(\log_2 r_1,\dots,\log_2 r_d)$（$r_i$ 为第 $i$ 腿展平秩，$\mathrm{GL}(d)^3$ 不变，任意 $d\ge2$ 精确可算）。三公理逐条审计：A1 精确向量加 $r_i(T\otimes S)=r_i(T)r_i(S)$（12 对）、A2 限制单调 + GL 不变（8 例）、A3 soft-max 宽 1（6 例）——全部 `OK`。
2. **`three_body_load_compatible_with_LOCAL_PROTO_04`**：把 $T$ 写为多项式矩阵 $M_T(x)=\sum_k x_k M_k$，$\Delta_T=\det M_T(x)$；三点奇异载荷 $\Lambda_3=\deg\gcd(\Delta_T,\partial_{x_0}\Delta_T,\dots,\partial_{x_{d-1}}\Delta_T)$ 是 $\mathrm{GL}(d)^3$ 不变量。经 $d=2..6$ 精确有理点认证（30/30）的闭式：$\Delta_Y=\prod_j x_j$、$\Delta_U=-x_0^{d-2}\sum_{k\ge1}x_k^2$，故 $\Lambda_3(Y)=0$，$\Lambda_3(U)=1\,(d=2)/0\,(d=3)/d-3\,(d\ge4)$。按 `LOCAL-PROTO-04` 与一阶割秩 $r_i$ 分列声明。
3. **`two_error_triple_with_explicit_bound`**：$(\epsilon,b,q)$ + `ERR-PROTO-05` 推论 $R\ge(1-\epsilon^2)r\frac{q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{q+b}$；$\epsilon=0.05,r=q=8$ 时 $b=0/2/4/8$ 下界 $5.54605/4.43751/3.69912/2.77282$，随 $b/q$ 单调下降。

## 2. 必败见证（随探测器入库，禁止删除）

- `BREAK(割分离)`：$W_\mu(Y)=W_\mu(U)=(\log_2 d)^3$（$d=2..8$）——三公理向量价格本身对三点共享索引割盲，D-A 盲区在三公理层复现。
- `BREAK(Λ₃ 通用分离)`：$d=3$ 时 $\Lambda_3(Y)=\Lambda_3(U)=0$，任何「任意 d 均分离」宣称必败；分离成立于 $d=2$ 与 $d\ge4$。
- 协议依赖对照：ATG 价格差在 $d=2$ 为 $-0.87744375$、$d=128$ 为 $+1.13387156$（方向翻转），单标量排序必须附（泛函, 规范化协议, 误差模型）三元组；本条款**不认领 ATG 的 $w/P$**，Ψ-hd/Ψ-3 仍为 `STRUCTURAL_ANALOGY`。

## 3. 门禁、P0 包同步与验证

- D-协议升 **v3.0**，增 §1.12 `GL-INVARIANT-CUT-PRICING-ADMISSIBILITY` 三字段门禁；`cut_pricing_gate()` 内部三项齐备但缺外部收讫返回 `UNTESTED`，缺内部项 `BREAK`，四项全真才 `OK`。
- `cut_pricing_probe.py`：5/5 探针、14/14 自测、确定性回执 `core_sha256 = e474e698a87edc5e30048f7e00950c44e935fc91bcabf4e68d275c63e9cffe4d`，篡改 exit=1；CI 增 `cut-pricing` job。
- **P0 外部收讫包同步升为五条**：新增 `protocol/receipt_requests/REQ-CUT-01.md`，`external_receipt_probe.py` 与 `external_receipt_results.json` 更新为 5 条请求（`core_sha256 = 56d96588dafd152ce5d35276aa237c11653fc04d56ed729a4e76bd13e603b943`），五条一律 `external_receipt_confirmed=false`；剩余排除项 ALPHA-03/ADELIC-01/BALANCE-01/VALUATION-01。
- 十套探测器全量回归 121/121 自测全绿；CI 19 jobs YAML 合法。

## 4. 下一步

按交接文档 §5：等待五条外部收讫签字回传；内部继续 P1 的另一项 `RESIDUE-ADELIC-01`（TOE 侧 `h(T)` 高度预算），及 P2 `RESIDUE-ALPHA-03` 四项合取（$\delta_1$ 第一性导出为硬前置）。
