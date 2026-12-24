# REQ-BALANCE-01 — `RESIDUE-BALANCE-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-BALANCE-01
current_verdict: Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)/L1，balance_status_on_101=BREAK(平衡条件未满足)
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.15 COINCIDENCE-BALANCE-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: COINCIDENCE-BALANCE-ADMISSIBILITY
gate_script: balance_budget_probe.py
receipt_file: balance_budget_results.json
core_sha256: 85c76336cb49e3531583eccb8fc9e6f41bf92979dbc67f7cd0dbff8c481b6718
checklist_anchor: 不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 $\alpha^{-1}$ 落在 $137\pm0.001$
```

## 1. 声明正文（内部已完成）

`BALANCE-PROTO-10` 把「多链数值汇合降低巧合概率」写成可机器复核的载体声明（不引用其他 PROTO 的中间结论，不触碰 `RESIDUE-ALPHA-03`）：
1. **声明三元组** $(\mathcal C,\pi,m)$：有限候选链空间 $\mathcal C$、归一化先验 $\pi$、链质量共轭均摊规则 $m$；缺项即巧合概率未定义；
2. **ATG 平衡条件与绝对谱高度**：$\beta(\mu)=\max_i\mu_i\le\tfrac12\iff h_\infty(\mu)=-\log_2\beta(\mu)\ge1$ bit，全局预算取全空间高度而非数值接近度 $\Delta$；
3. **有限空间天花板**：前瞻均匀先验命中 $s$ 条线的代价 $h_t=\log_2(N/s)\le\log_2N$，有限枚举不得声称「不可能巧合」；
4. **选择偏倚崩溃律与独立性**：$\mu_t=s/k+(k-s)/(kN)$，有限 $N$ 存在当且仅当 $2s<k$ 且 $N\ge\lceil2(k-s)/(k-2s)\rceil$；前瞻独立三链代价 $k\log_2N$ 对 $k$ 可加，共享目标选择塌缩为 $0$ bit。

## 2. 必败见证对照（不可删除）

- 原 `must_fail_sentence`：「不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 $\alpha^{-1}$ 落在 $137\pm0.001$」→ **现假**：`framework/101` 五项声明全缺（$p_{\max}=137$ 与 $n_{\rm CS}=137$ 直接取目标整数值），体检门禁 `BREAK`。
- **选择偏倚崩溃**：$k=3$ 中 $s=2$ 条按目标反解时 $\mu_t=\tfrac23+\tfrac1{3N}>1/2$ 对任意有限 $N$ 成立；示意 $\mathcal C=\{100,\dots,200\}$ 上 $\beta=203/303\approx0.669966997$、`BREAK(平衡条件)`、$h_t\approx0.57783807$ bit。增加按目标挑选的链不降低巧合代价。
- **接近度≠高度**：报告值 $137.0/137.036/137.036$ 的最大偏差 $0.036$ 不能替代全空间高度预算。
- **内部收口的含义**：仅表示判据与必败见证已书面声明并机器复核；**不宣称** `framework/101` 三链汇合主张成立，原文本仍维持 `Circular-Pending` 实质与 L1。

## 3. 机器复核入口

`python framework/balance_budget_probe.py --verify-receipt framework/balance_budget_results.json`（5/5 探针、27/27 自测；`core_sha256 = 85c76336…6718`；`balance_gate()` 对 `framework/101` 五项全缺返回 `BREAK`，内部五项齐备但缺外部收讫返回 `UNTESTED`）。

## 4. 请求审阅方确认

仅请确认 §1.15 五字段声明与 §2 必败见证范围；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**，且不得连带升级 `RESIDUE-ALPHA-03`。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
