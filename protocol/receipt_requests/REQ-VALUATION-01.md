# REQ-VALUATION-01 — `RESIDUE-VALUATION-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-VALUATION-01
current_verdict: Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.14 VALUATION-COHERENCE-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: VALUATION-COHERENCE-ADMISSIBILITY
gate_script: valuation_coherence_probe.py
receipt_file: valuation_coherence_results.json
core_sha256: 53808d3d611d545a8f3847c3b809450954a792cf72492e2c3e8996c24a777924
checklist_anchor: 取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界
```

## 1. 声明正文（内部已完成）

`VALUATION-PROTO-09` 定位赋值相容性的精确断点（不引用 `CUT-PROTO-07` / `LOCAL-PROTO-04` 的中间结论）：
1. **有效整除增益**：ATG 下界中的整除阶须取分母位置 $v_b$ 的有效增益 $q_{\rm eff}=\gamma_{v_b}(G)=\min_{i,j}v_{v_b}(G_{ij})$；同赋值 $p=\ell$ 时 $q_{\rm eff}=q$、混赋值 $p\neq\ell$ 时 $q_{\rm eff}=0$；
2. **统一下界**：$B_m(\epsilon,b,q_{\rm eff},r)=(1-\epsilon^2)r(q_{\rm eff}-c_m)/(q_{\rm eff}+b)$，$c_m=\log_m(1+\epsilon/\sqrt{1-\epsilon^2})$；对 $m\in\{2,3,5,7\}$ 载体独立、随 $b/q$ 单调不增，$\epsilon=0.05,b=0,q_{\rm eff}=8,r=8$ 时 $B_2=7.90970083$；
3. **受控 adelic 家族**：$S_b\cap S_q\neq\emptyset$ 且存在公共位置 $v_*$ 满足 $\delta_*=b_*/q_*\to0$，链级按 `ERR-PROTO-05` 复合地板律 $(b_c,q_c)=(b_k,\min_i q_i)$ 总账。

## 2. 必败见证对照（不可删除）

- 原 `must_fail_sentence`：「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ **现假**：$p=2,\ell=3,q=1,b=4$ 时 $\gamma_2(G)=0$、$B_2=0$，代数格 $2^{-4}\mathbb Z+3^1\mathbb Z$ 的最小正步长恒 $1/16<1$，与 $q$ 无关；一般崩溃阈值为 $p^{bR}>\ell^{q(s-R)}$。
- **高度预算正交**：同高度 $h=\log6$ 的两实例 $T_{\rm coh}=(1/2)^7,3$ 与 $T_{\rm inc}=(1/6)^8$ 均满足 `ADELIC-PROTO-08` 的 $\kappa\le h$，但有效增益分别为 $q$ 与 $0$；故标量 $h(T)$ 不能替代位置配对声明。
- **内部收口的含义**：仅表示断点已书面定位且必败见证机器复核，**不宣称**混赋值可恢复余子式下界。

## 3. 机器复核入口

`python framework/valuation_coherence_probe.py --verify-receipt framework/valuation_coherence_results.json`（5/5 探针、20/20 自测；`core_sha256 = 53808d3d…7924`；`valuation_coherence_gate()` 内部四项齐备但缺外部收讫返回 `UNTESTED`）。

## 4. 请求审阅方确认

仅请确认 §1.14 四字段声明与 §2 必败见证范围；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
