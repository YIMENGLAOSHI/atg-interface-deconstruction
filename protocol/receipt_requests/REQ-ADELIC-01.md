# REQ-ADELIC-01 — `RESIDUE-ADELIC-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-ADELIC-01
current_verdict: Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.13 ADELIC-HEIGHT-BUDGET-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: ADELIC-HEIGHT-BUDGET-ADMISSIBILITY
gate_script: adelic_height_probe.py
receipt_file: adelic_height_results.json
core_sha256: b09ddaaf407893f5209191bb90429d30140a1c6041b61485960ca3d5659519fa
checklist_anchor: 仅用 Archimedean 高度即可闭合全位置亏损
```

## 1. 声明正文（内部已完成）

`ADELIC-PROTO-08` 独立构造 TOE 侧全局高度与局部亏损预算（不引用 `CUT-PROTO-07` / `LOCAL-PROTO-04` 的中间结论）：
1. **全局高度**：$T=N/D$ 既约（$\gcd(N_{\text{全部}}\cup\{D\})=1$）⇒ $h(T)=\log\max(\|N\|_\infty,D)=\sum_{v\in M_{\mathbb Q}}H_v(T)$，其中 $H_v(T)=\log\max(1,\max_\alpha|T_\alpha|_v)$；
2. **局部亏损预算**：$\mathbb E P_v(T)=\frac1n\sum_\alpha\log^+|T_\alpha|_v$，$\ell_v=H_v-\mathbb E P_v\ge0$ ⇒ $\kappa=\sum_v\ell_v\le 1\cdot h(T)$，$\lambda=1$ 渐近锐（$T=(1^{n-1},M)$ 时 $\kappa/h=1-1/n\to1$）；
3. **标量极限**：$n=1$ 时 $\kappa=0$，退化为经典乘积公式 $\sum_v\log|x|_v=0$。

## 2. 必败见证对照（不可删除）

- 原 `must_fail_sentence`：「TOE 已有可计算的全局 `h(T)` 使局部亏损闭合」→ 现已构造；新的必败句为「**仅用 Archimedean 高度即可闭合全位置亏损**」→ **现假**：对 $T_a=(2^{-a},1^{7})$，$H_\infty=0$ 而 $\kappa=(1-\tfrac18)a\ln2\to\infty$（$a=8$ 时 $4.85203$），任何有限 $\lambda$ 均失败；完整 Weil 高度 $h=a\ln2$ 以 $\lambda=1$ 闭合（比值 $0.875$）。
- **规范化依赖**：未约分表示 $(N'=(2,2,2,2),D'=4)$ 使高度虚高 $\log2$ 而局部亏损不变，故必须声明既约清分母协议。
- **不收口 `RESIDUE-VALUATION-01`**：$h(T)$ 仅为 §1.8 `valuation_coherence` 提供「带高度预算的受控 adelic 家族」合法载体；混赋值 $1/16<1$ 的余子式下界崩溃仍成立。

## 3. 机器复核入口

`python framework/adelic_height_probe.py --verify-receipt framework/adelic_height_results.json`（5/5 探针、22/22 自测；`core_sha256 = b09ddaaf…9fa`；`adelic_height_gate()` 内部三项齐备但缺外部收讫返回 `UNTESTED`）。

## 4. 请求审阅方确认

仅请确认 §1.13 三字段声明与 §2 必败见证范围；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
