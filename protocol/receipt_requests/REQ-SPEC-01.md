# REQ-SPEC-01 — `RESIDUE-SPEC-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-SPEC-01
current_verdict: Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: §1.11 SPECTRAL-BUDGET-ADMISSIBILITY
clause_doc: INTERFACE_DECONSTRUCTION_CHECKLIST.md
clause_marker: SPECTRAL-BUDGET-ADMISSIBILITY
gate_script: spectral_budget_probe.py
receipt_file: spectral_budget_results.json
core_sha256: 933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed
checklist_anchor: 同一不变量的优劣排序在平衡分位与 kmeans 码本下一致
```

## 1. 声明正文（内部已完成）

§1.11 四字段：`functional_triple`（泛函, 规范化协议, 误差模型）、`direct_sum_law`（直并谱集定律 λ₂ 断接归零＝soft-min；join 精确公式 $\min(N,n_2+\lambda_2(G),n_1+\lambda_2(H))$ 超可加，加法是下预算）、`bottleneck_budget`（预算方向为最差割上界，RQ 桥割 + 归一化 Cheeger $\Phi^2/2\le\tilde\lambda_2\le2\Phi$，$K_8$ 饱和 8/7）、`homogeneity`（1 次正齐次与常数校准尺度不变）。宣称「拼接后 λ₂ ≤ 部件之和」当上界即 `BREAK`。

## 2. 必败见证对照

- `must_fail_sentence`：「同一不变量的优劣排序在平衡分位与 kmeans 码本下一致」→ **现假**（C-011：平衡分位 λ₂ 0.6092 > TRANS 0.5920；kmeans 反超 0.6187 < 0.6317）。
- 局部⇒全局必败见证：barbell $K_4-e-K_4$ 组件 λ₂ = 4 vs 全局 0.354，塌缩 11.3 倍。
- 与 `ATG_AXIOM_CHECK.md` 一致：$\lambda_2$ 非 ATG 型可加定价（$C(v)$ 判 `NOT_ATG_AXIOMATIC`），仅作为带协议的瓶颈预算存活。

## 3. 机器复核入口

`python framework/spectral_budget_probe.py --verify-receipt framework/spectral_budget_results.json`（5/5 探针、16/16 自测；`core_sha256 = 933010a3…ea2ed`）。

## 4. 请求审阅方确认

仅请确认三元组 + soft-min/join 法则 + 瓶颈上界 + 齐次性四字段足以支撑带协议引用；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
