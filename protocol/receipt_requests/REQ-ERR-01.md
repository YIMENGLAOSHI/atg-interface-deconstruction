# REQ-ERR-01 — `RESIDUE-ERR-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-ERR-01
current_verdict: Reconciled(ERR-PROTO-05 条款已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.10 COMPOSITION-STABILITY-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: COMPOSITION-STABILITY-ADMISSIBILITY
gate_script: two_error_composition_probe.py
receipt_file: two_error_composition_results.json
core_sha256: 28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d
checklist_anchor: 固定 `ε` 即可保证逐层粗粒化的秩下界不塌缩
```

## 1. 声明正文（内部已完成）

单一 $\varepsilon$ 升为三元组 $(\epsilon,b,q)$ 后仍不够：粗粒化链须额外满足 §1.10 四字段门禁——`floor_law`（复合 $(b_c,q_c)=(b_k,\min_i q_i)$，一次性应用 Theorem 2.1）、`monotone_floors`（地板单调不增或显式报 $\delta_{\rm chain}=b_k/\min_i q_i$）、`norm_control`（$\epsilon_c\le\Gamma\sum_i\epsilon_i$）、`total_budget`（报复合一次性下界 $R\ge(1-\epsilon_c^2)r\frac{q_c-c_c}{q_c+b_c}$）。`b/q→0` 链稳定性＝「每步 $b_i/q_i\to0$ ∧ 单调地板」两条件合取。

## 2. 必败见证对照

- `must_fail_sentence`：「固定 `ε` 即可保证逐层粗粒化的秩下界不塌缩」→ **现假**。
- 单步 D-C：$b/q=3$ 时下界 7.910→1.977。
- 链级见证 $[(1,10),(100,1000)]$：每步比值均 0.1，链比值 10；混赋值复合崩溃 $4\cdot(-2)+9\cdot1=1$。
- 裁决：`BREAK` 对「逐步相容 ⇒ 链相容」全称宣称；门禁 `composition_gate()` 三态 `OK/UNTESTED/BREAK`。

## 3. 机器复核入口

`python framework/two_error_composition_probe.py --verify-receipt framework/two_error_composition_results.json`（5/5 探针、18/18 自测；`core_sha256 = 28a5d152…6c20d`）。

## 4. 请求审阅方确认

仅请确认上述四字段条款与必败见证是否足以作为存活条件；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
