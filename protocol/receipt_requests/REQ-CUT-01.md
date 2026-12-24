# REQ-CUT-01 — `RESIDUE-CUT-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-CUT-01
current_verdict: Reconciled(CUT-PROTO-07 内部三项已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.12 GL-INVARIANT-CUT-PRICING-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: GL-INVARIANT-CUT-PRICING-ADMISSIBILITY
gate_script: cut_pricing_probe.py
receipt_file: cut_pricing_results.json
core_sha256: e474e698a87edc5e30048f7e00950c44e935fc91bcabf4e68d275c63e9cffe4d
checklist_anchor: 任意三点共享索引的区分信息可由全部二体切片恢复
```

## 1. 声明正文（内部已完成）

`CUT-PROTO-07` 落实三项内部解锁条件：
1. **GL-不变任意 d 三公理向量价格** $W_\mu(T)=(\log_2 r_1,\dots,\log_2 r_d)$（$r_i$ 为第 $i$ 腿展平秩，$\mathrm{GL}(d)^3$ 不变）：A1 精确向量加（$r_i(T\otimes S)=r_i(T)r_i(S)$）、A2 限制单调与 GL 不变、A3 soft-max 宽 1；
2. **三点奇异载荷** $\Lambda_3(T)=\deg\gcd(\Delta_T,\partial_{x_0}\Delta_T,\dots,\partial_{x_{d-1}}\Delta_T)$，其中 $\Delta_T=\det(\sum_k x_k M_k)$；按 `LOCAL-PROTO-04` 与一阶割秩分列声明；
3. **双误差显式下界**：$(\epsilon,b,q)$ + `ERR-PROTO-05` 推论 $R\ge(1-\epsilon^2)r\frac{q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{q+b}$。

## 2. 必败见证对照（不可删除）

- `must_fail_sentence`：「任意三点共享索引的区分信息可由全部二体切片恢复」→ **现假**（D-A 割秩恒 $[d,d,d]$；Ψ-hd 1 vs 0、Ψ-3 $\binom d2$ vs 0；$C(v)$ 经 A1/A3 `BREAK` 判 `NOT_ATG_AXIOMATIC`）。
- `BREAK(割分离)`：$W_\mu(Y)=W_\mu(U)=(\log_2 d)^3$ 对 $d=2..8$ 全部成立——三公理价格本身割盲。
- `BREAK(Λ₃ 通用分离)`：$d=3$ 时 $\Lambda_3(Y)=\Lambda_3(U)=0$（$\Delta_U=-x_0(x_1^2+x_2^2)$ 无重因子）；分离成立于 $d=2$ 与 $d\ge4$。
- **不认领 ATG**：本条不宣称 $W_\mu/\Lambda_3$ 等于 ATG 的 $w/P$；ATG 价格差在 $d=2$ 为 $-0.87744375$、$d=128$ 为 $+1.13387156$（方向翻转），故单标量排序必附三元组。

## 3. 机器复核入口

`python framework/cut_pricing_probe.py --verify-receipt framework/cut_pricing_results.json`（5/5 探针、14/14 自测；`core_sha256 = e474e698…ffe4d`；`cut_pricing_gate()` 内部三项齐备但缺外部收讫返回 `UNTESTED`）。

## 4. 请求审阅方确认

仅请确认 §1.12 三字段声明与 §2 必败见证范围；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
