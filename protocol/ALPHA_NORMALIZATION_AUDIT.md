# α_em 口径灵敏度与自由度审计：framework/03 §3.2 / §5.1

> **编号**：framework 方法论条目（D-协议 v2.4 配套）
> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（纯内部一致性审计；非物理理论主张）
> **可复跑工件**：`framework/alpha_normalization_audit.py` → `framework/alpha_normalization_results.json`（5/5 体检、8/8 自测、确定性 `core_sha256 = 134f6990a05d3a993b888b2f54abe128ff6d1c4568b9773942a7623b08f4833e`）

## 1. 触发与一处自我更正

`RESIDUE-NORM-02` 收口时，§5.1 定理 5.1.2 被登记为「下游口径依赖待独立复核」。复核首先更正 v2.3 注释的一处归因错误：**NORM-PROTO-03 的口径 Q 与口径 W 共享同一个 $C(v)=\delta_1\deg_w(v)$**，二者只改变拉普拉斯谱（$\tilde L=\delta_1L$），并不改变 $\langle C\rangle$。真正让 §5.1 右端变化的是**衰减核边值 $\delta_1$ 的选值**（$1/2$ vs $1$）：$\langle C\rangle\propto\delta_1$，而公式二次依赖 $\langle C\rangle$，故 $\delta_1$ 翻倍使 $\alpha_{em}$ 右端变 4 倍，反解 $\ell_{causal}/\ell_P$ 变 $\sqrt2$ 倍（A1 实测 4.0 / 1.414213562373）。

## 2. 五项体检结果

| 编号 | 被检对象 | 实测 | 裁决 |
|---|---|---|---|
| **A1** | 衰减核归一化灵敏度 | $\delta_1:1/2\to1$ ⇒ $\alpha_{em}$ ×4、反解 $x=\ell_c/\ell_P$ ×$\sqrt2$；Q/W 口径不改 $\langle C\rangle$ | 确认 4 倍灵敏度，归因修正为核归一化 |
| **A2** | 定理 5.1.2 自由度 | 1 个观测量 vs 3 个未独立测定量 $(\ell_c/\ell_P,\ N_{nodes},\ \langle C\rangle)$ ⇒ **2 自由度**；18 组任意 $(\delta_1,N,\bar\deg)$ 网格全部可反解 $x$ 精确命中 137.035999084 | **插值恒等式**，无前瞻预言力 |
| **A3** | 定理 3.2.2 的 $C_{norm}$ | $\alpha(4)=\frac{\pi^3}{4}C_{norm}$，命中目标须 $C_{norm}=\frac{4}{\pi^3\alpha^{-1}_{\exp}}\approx9.414\times10^{-4}$；原文自承「选择适当的归一化」 | 显式自由拟合常数 |
| **A4** | 定理 3.2.1 量纲 | $d=4$ 时 $\hbar c/\ell_P^{4}$ 的长度幂次 $3-4=-1$，按 SI 量纲非无量纲；文本未声明普朗克单位无量纲化 | **量纲未闭合**；若取普朗克单位则平凡闭合但无独立标定 |
| **A5** | 跨文档失败模式 | 与 `framework/101` 的 `RESIDUE-BALANCE-01` 同为 `TARGET_VALUE_BACK_SOLVE`（目标 137 作输入而非输出） | 同一结构性缺陷的第二次出现 |

## 3. 裁决与残余登记

`RESIDUE-ALPHA-03`：`DERIVATION/Number` → `含自由归一化与尺度输入的插值恒等式`；`Overclaim(TARGET_VALUE_BACK_SOLVE)` / **L1**，**`eligible_to_promote=false`**、**`receiptConfirmed=false`**。

- **`must_fail_sentence`**：「在 `framework/03` 内部不另引先验、不事后反解 $\ell_{causal}/\ell_P$ 与 $C_{norm}$、不依赖 $\delta_1$ 选值的情况下，仅由现有定义即可前瞻性给出 $\alpha^{-1}=137.035999084\pm0.001$」——当前不可证成。
- **解锁判据（四项合取）**：① $\delta_1$ 由第一性原理导出而非选值；② $\ell_{causal}/\ell_P$ 与 $N_{nodes}$ 由独立图系综测定；③ 不使用目标 137.036 反解任何输入；④ 外部收讫。

这与 `RESIDUE-BALANCE-01`（101 三链汇合）构成同一失败模式的两个独立实例：两者都不否认 $\alpha^{-1}\approx137$ 的经验事实，只否认「本框架已把它推导出来」的越级宣称。按账号 `evidence-schema` 纪律，均停在 L1，不得自动升级。

## 4. 边界与关系

- 本审计**不否定** §1.3 的口径化修复：`RESIDUE-NORM-02` 的 `Reconciled` 仅针对「定义 1.2.1 与谱表示 1.3.2/1.3.3/1.3.4 的内部一致性」，与 §5.1 的数值预言力是两层问题；
- `RESIDUE-VALUATION-01`（$2^{-b}$ 与 $3^q$ 混用）不受影响，仍为 `BREAK(valuation_coherence)` / L1；
- 与 `UNIFIED_MATH_TOOLKIT.md` 五步工艺一致：本审计正是第 2 步「必败探针」在 TOE 自身数值推导上的一次应用，而不是引入新外部理论。
