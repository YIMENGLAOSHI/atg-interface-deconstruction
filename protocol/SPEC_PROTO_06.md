# λ₂ 谱局部—整体拼接预算条款（SPEC-PROTO-06）

> **编号**：framework 方法论条目（与 `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.9 §1.11、`NORM-PROTO-03`、`UNIFIED_MATH_TOOLKIT.md` §4 候选 3 配套）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/spectral_budget_probe.py` → `framework/spectral_budget_results.json`（5/5 探针、16/16 自测、确定性 `core_sha256 = 933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed`）

---

## 1. 目的：把 λ₂ 重述为可拼接的局部—整体预算

`UNIFIED_MATH_TOOLKIT.md` §4 候选 3（清单最后一条）：「$\lambda_2$ / 谱三元组 → 用 soft-max 与规范化协议重述为可拼接的局部—整体预算」。本条目给出定量裁决：λ₂ 的拼接法则是 **soft-min（瓶颈归零）而非 ATG soft-max**，预算方向是**最差割的上界**而非局部连通性的下界。

## 2. 三元组与齐次性（S6.1）

**三元组声明**（C-009/C-011 纪律）：
- 泛函：$\lambda_2$（组合 Laplacian 代数连通度；对照口径 $\tilde\lambda_2$ 为归一化 Laplacian 谱隙）；
- 规范化协议：`NORM-PROTO-03` 口径声明 + 权重 1 次齐次（无额外归一化）；
- 误差模型：谱不变量精确复核（trace/trace $L^2$/det）+ 数值容差 $10^{-8}$。

**命题 2.1（1 次正齐次）**：$\lambda_2(c\cdot w)=c\,\lambda_2(w)$（4 图 × 2 尺度精确实测；ATG §3 的齐次性要求以 `STRUCTURAL_ANALOGY` 满足）。

## 3. 拼接法则（S6.2/S6.3）

**命题 3.1（直并谱集定律）**：$\operatorname{spec}(G\sqcup H)=\operatorname{spec}(G)\cup\operatorname{spec}(H)$，故 $\lambda_2(G\sqcup H)=0$（零重数 = 2）。**断接即预算归零**——soft-min 的极端形式；与 ATG soft-max 的差距为正（4 对图实测）⇒ **λ₂ 不是 ATG 型可加定价**（与 `ATG_AXIOM_CHECK` 的 `NOT_ATG_AXIOMATIC` 一致）。

**命题 3.2（join 精确公式与超可加）**：
$$\lambda_2(G\vee H)=\min\bigl(N,\ n_2+\lambda_2(G),\ n_1+\lambda_2(H)\bigr)\ \ge\ \lambda_2(G)+\lambda_2(H),$$
等号当且仅当某侧 $\lambda_2=n$（完备图）。实测：等号见证 $K_3\vee K_3=K_6$（6=6），严格见证 $P_3\vee P_3$（4>2）。**加法是 join 的下预算，不是上预算**——任何把「拼接后 λ₂ ≤ 部件之和」当上界使用的推导都会被击穿。

## 4. 瓶颈预算（S6.4）

**命题 4.1（割上界）**：对任意 $S\subset V$，$\lambda_2\le \mathrm{RQ}(x_S)$，$x_S$ 取 $S$ 内 $1/\mathrm{vol}(S)$、外 $-1/\mathrm{vol}(\bar S)$；桥割实测 barbell $\lambda_2=0.354\le 0.490$。

**命题 4.2（归一化 Cheeger）**：$\Phi^2/2\ \le\ \tilde\lambda_2\ \le\ 2\Phi$（5 图族精确实测；$K_8$ 上界饱和 $\tilde\lambda_2=2\Phi=8/7$）。

**必败见证（barbell $K_4-e-K_4$）**：组件 $\lambda_2(K_4)=4$，拼接后全局 $\lambda_2=0.354$，塌缩 11.3 倍。「各组件高连通即可保证拼接后全局谱连通」→ 现假。**预算方向只能是：全局谱价 ≤ 最差割的 RQ / $2\Phi$**，局部连通性不给全局下界。

## 5. 协议依赖（S6.5）

- 常数校准 $\delta_1$（`NORM-PROTO-03`）：union/join 各律在权重缩放下精确不变（×2 实测）—— laws 是口径无关的**结构律**；
- C-011 引用回归（`degeneracy-phase-study` 1044 图）：平衡分位 LAM2 0.6092 > TRANS 0.5920，kmeans 0.6187 < 0.6317 排名翻转，方法差 > 种子波动 0.0048 —— 谱**判别力**依赖（泛函, 规范化协议, 误差模型）三元组。

## 6. 条款 SPEC-PROTO-06（写入 D-协议 §1.11）

凡把谱量用于拼接/跨层推导，须交出四字段：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `functional_triple` | 报（泛函, 规范化协议, 误差模型）三元组 | 跨码本/协议比大小（C-011） |
| `direct_sum_law` | 声明 `soft-min`（断接归零 / join min-公式）；宣称 `additive` 上界即 `BREAK` | 「拼接后 λ₂ ≤ 部件之和」当上界 |
| `bottleneck_budget` | 预算方向为上界（RQ / $2\Phi$）；局部连通性不作全局下界 | 「组件高连通 ⇒ 全局高 λ₂」（barbell） |
| `homogeneity` | 声明 1 次齐次与常数校准换算 | 未声明口径直接引用 $\langle C\rangle$ 型谱量 |

裁决三态 `OK / UNTESTED / BREAK`（机器门禁 `spectral_budget_gate()`，S15 已知答案）。

## 7. 裁决与残余

- **`RESIDUE-SPEC-01` 存活条件内部落实**：直和法则（soft-min + join 公式）与齐次性已书面声明并机器复核 → `verdict: Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)`；维持 L1、`receiptConfirmed=false`、`eligible_to_promote=false`（外部收讫仍缺）。
- **`UNIFIED_MATH_TOOLKIT.md` §4 三条候选全部执行完毕**；边界：本条目不把 λ₂ 写成 ATG 可加定价（恰已证否），不改变任何物理数值宣称，C-011 数据为引用非重算。
