# λ₂ 谱局部—整体拼接预算条款（SPEC-PROTO-06）与 `RESIDUE-SPEC-01` 条款落实

> **编号**：framework 方法论条目（D-协议 v2.9；与 `UNIFIED_MATH_TOOLKIT.md` §4 候选 3 配套）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理主张）
> **归档镜像**：`YIMENGLAOSHI/atg-interface-deconstruction/docs/17-谱拼接预算条款与RESIDUE-SPEC-01落实.md`
> **可复跑工件**：`framework/spectral_budget_probe.py` → `framework/spectral_budget_results.json`（5/5 探针、16/16 自测、确定性 `core_sha256 = 933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed`）
> **边界**：不认领 ATG 定理、不把 λ₂ 写成 ATG 可加定价（恰已证否）；C-011 数据为引用非重算；不改变任何物理数值宣称。

---

## 1. 总裁决

`UNIFIED_MATH_TOOLKIT.md` §4 候选 3（三条候选至此**全部执行完毕**）：把 λ₂/谱三元组用 soft-max 与规范化协议重述为可拼接的局部—整体预算。结论：

| # | 结论 | 实测 |
|---|---|---|
| 1 | **三元组 + 齐次性**：λ₂ 满足 1 次正齐次 $\lambda_2(c\cdot w)=c\,\lambda_2(w)$（ATG §3 齐次性要求，`STRUCTURAL_ANALOGY`） | 4 图 × 2 尺度精确 |
| 2 | **直并谱集定律**：spec(G⊔H)=spec(G)∪spec(H) ⇒ λ₂ 断接归零（零重数=2）——soft-min 极端化，非 ATG soft-max ⇒ λ₂ 非 ATG 型可加定价 | 4 对图谱集逐一比对 |
| 3 | **join 精确公式与超可加**：$\lambda_2(G\vee H)=\min(N,n_2+\lambda_2(G),n_1+\lambda_2(H))\ge\lambda_2(G)+\lambda_2(H)$；等号见证 $K_3\vee K_3$（6=6）、严格见证 $P_3\vee P_3$（4>2）。**加法是 join 的下预算，不是上预算** | 5 对图 |
| 4 | **瓶颈预算方向**：$\lambda_2\le\mathrm{RQ}(\text{桥割})$（barbell 0.354≤0.490）且 $\Phi^2/2\le\tilde\lambda_2\le 2\Phi$（5 图族，$K_8$ 上界饱和 $8/7$） | 精确割枚举 |
| 5 | **必败见证（barbell $K_4-e-K_4$）**：组件 $\lambda_2(K_4)=4$ vs 全局 0.354，塌缩 11.3 倍——「组件高连通 ⇒ 全局高 λ₂」现假 | 精确构造 |
| 6 | **协议依赖**：常数校准下 union/join 律尺度不变；C-011 引用回归（平衡分位 LAM2 0.6092 vs TRANS 0.5920，kmeans 反转 0.6187 vs 0.6317，差 > 种子波动 0.0048） | 缩放实测 + 引用 |

## 2. 条款 SPEC-PROTO-06（D-协议 v2.9 §1.11 `SPECTRAL-BUDGET-ADMISSIBILITY`）

四字段：`functional_triple`（三元组）/ `direct_sum_law`（声明 soft-min/join 公式；`additive` 上界即 `BREAK`）/ `bottleneck_budget`（上界方向）/ `homogeneity`（1 次齐次 + 校准换算）。机器门禁 `spectral_budget_gate()`（S15 三态已知答案）。

## 3. `RESIDUE-SPEC-01` 收口

存活条件内部落实：三元组 + 直和法则（soft-min/join 超可加）+ 瓶颈上界 + 齐次性均已机器复核 → `verdict: Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)`；维持 L1、`receiptConfirmed=false`、`eligible_to_promote=false`（解锁仅余外部收讫）。

## 4. 自测与回执

16/16 已知答案（谱不变量精确 trace/trace L²/整点核 det ×4、直并谱集定律、join 公式、超可加等号/严格见证、barbell 必败、RQ 上界、归一化 Cheeger、齐次性、尺度不变、C-011 引用回归、soft-max 差距为正、门禁三态、篡改检出）；5/5 探针（P1 校准/齐次、P2 直并、P3 join、P4 瓶颈、P5 协议依赖）；`core_sha256 = 933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed`，篡改 exit=1、逐字节确定；既有七套探测器（含 v2.8 复合探测器）无回归。

## 5. 落库

- **TOE-SYLVA `e55763af`**：`framework/SPEC_PROTO_06.md`、`spectral_budget_probe.py`、`spectral_budget_results.json`、`INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.9（§1.11 + §2.1/2.2/4.3 更新）、`UNIFIED_MATH_TOOLKIT.md` §4 三候选标记 ✅、CI 新增 `spectral-budget` job（含 numpy 安装）；
- **归档库**：`docs/17` + `protocol/` 同源副本（checklist、toolkit 同步 v2.9）。
