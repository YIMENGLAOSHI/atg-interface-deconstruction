# ALPHA-PROTO-11：δ₁ 第一性原理准入门槛、反解不可辨识性与诱饵目标检验

> **编号**：framework 方法论条款（固化 `RESIDUE-ALPHA-03` 硬前置，对应 D-协议 §1.16 `FIRST-PRINCIPLES-DERIVATION-ADMISSIBILITY`；**不收口、不升档、不进入 P0 收讫包**）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/alpha_derivation_gate_probe.py` → `framework/alpha_derivation_gate_results.json`（5/5 探针、24/24 自测、确定性 `core_sha256 = 94fca409e52c2ccef4a28e3a7d909da8e98ce1413f64c6976e3eea1cc968a726`）
> **独立性纪律**：本条款不引用 `CUT-PROTO-07` / `ADELIC-PROTO-08` / `VALUATION-PROTO-09` / `BALANCE-PROTO-10` 的中间结论；不改变 `framework/03`、`ALPHA_NORMALIZATION_AUDIT.md` 的任何既有公式或回执；**不宣称** $\alpha^{-1}=137.035999084$ 已被推导，也不把 `RESIDUE-ALPHA-03` 纳入八条 P0 外部收讫请求。

---

## 1. 目标与三元组报告

`RESIDUE-ALPHA-03` 的四项合取中，第①项「$\delta_1$ 由第一性原理导出而非选值」是**硬前置**：在其未满足前禁止任何 $137$ 口径的复述。既往 `ALPHA_NORMALIZATION_AUDIT.md`（A1–A5）已实测 2 自由度、18 组网格全可反解命中，但「为什么这构成不可辨识、以及什么条件才足以解除」尚缺可机器判定的准入门槛。本条款把硬前置写成显式闭式定律与门禁，按 §1.7 报三元组：

| 字段 | 声明 |
|---|---|
| 泛函 | `framework/03` §5.1 $\alpha^{-1}=(16/\pi^3)x^4N/(\delta_1^2m^2)$ 及其精确反解 $x^*(\tau;\delta_1,N,m)$ |
| 规范化协议 | `ALPHA-PROTO-11`：四维输入 $(\delta_1,x,N,m)$ 与观测目标 $\tau$ 分离；诱饵目标不变性检验 |
| 误差模型 | 水平集 $\Phi^{-1}(\tau)$ 的不可辨识性（3 维 / 固定 $\delta_1$ 后 2 自由度）；口径 Q/W 不改 $\langle C\rangle$ |

**必败句**（沿用 `ALPHA_NORMALIZATION_AUDIT.md` §3 原文）：「在 `framework/03` 内部不另引先验、不事后反解 $\ell_{causal}/\ell_P$ 与 $C_{norm}$、不依赖 $\delta_1$ 选值的情况下，仅由现有定义即可前瞻性给出 $\alpha^{-1}=137.035999084\pm0.001$」→ **当前不可证成**。

## 2. 定义与命题

记 $x=\ell_{causal}/\ell_P$、$m=\overline{\deg_w}$、$N=N_{nodes}$、$\delta=\delta_1$，且 $\langle C\rangle=\delta\,m$。`framework/03` §5.1 定理 5.1.2 等价于预测映射
$$\Phi(\delta,x,N,m)\ :=\ \alpha^{-1}\ =\ \frac{16}{\pi^3}\,x^4\,\frac{N}{\delta^2 m^2}.$$

**命题 11.1（弹性律与 $\delta_1$ 四倍灵敏度）**：
$$\frac{\partial\ln\alpha^{-1}}{\partial\ln x}=+4,\qquad \frac{\partial\ln\alpha^{-1}}{\partial\ln\delta}=-2,\qquad \frac{\partial\ln\alpha^{-1}}{\partial\ln N}=+1,\qquad \frac{\partial\ln\alpha^{-1}}{\partial\ln m}=-2.$$
故 $\delta:1/2\to1$ 使 $\alpha_{em}$ 严格 $\times4$、$\alpha^{-1}\times1/4$、反解 $x\times\sqrt2$，与 `ALPHA_NORMALIZATION_AUDIT.md` A1 一致；口径 Q/W 只改拉普拉斯谱 $\tilde L=\delta_1L$，不改 $\langle C\rangle$，因而不是 4 倍灵敏度的来源。

**命题 11.2（精确反解与 3 维不可辨识性）**：对任意目标 $\tau>0$ 与任意 $(\delta,N,m)>0$，存在唯一
$$x^*(\tau;\delta,N,m)\ =\ \Bigl(\frac{\pi^3\,\tau\,\delta^2 m^2}{16\,N}\Bigr)^{1/4},\qquad \Phi(\delta,x^*,N,m)=\tau .$$
因此水平集 $\Phi^{-1}(\tau)\subset\mathbb R^4_{>0}$ 是 3 维流形（4 未知量 − 1 标量约束）；即便把 $\delta_1$ 固定，仍余 $3-1=2$ 自由度（与 A2 一致）。锚点 $\delta=1/2,N=1000,m=4$ ⇒ $x^*=1.015210438$；18 组 $(\delta\in\{1/2,1\},N\in\{10^2,10^3,10^4\},m\in\{2,4,6\})$ 全部精确命中 $137.035999084$。**任何对该数值的拟合都不能区分这 18 组参数，故公式是插值恒等式而非前瞻推导。**

**命题 11.3（零自由度前瞻判据与硬前置①的精确断点）**：仅当输入向量 $\theta=(\delta,x,N,m)$ 全部由**不依赖 $\tau$** 的理论原语固定时，$\Phi(\theta)$ 才构成前瞻预测。当前 `framework/03` §1.2.1 由无自环 $d_G\ge1$ 取衰减核 $\delta(u,v)=1/(1+d_G(u,v)^2)$ 得 $\delta_1=1/2$：这是**定义惯例固定**，文本并未从第一性原理排除 $\delta\equiv1$ 或其他归一化选择；由命题 11.1，该选择在 $\alpha_{em}$ 上带来 4 倍后果。故「$\delta_1$ 第一性原理导出」仍未满足，硬前置①不得标真。

**命题 11.4（诱饵目标不变性检验）**：若某输入由目标反解得到，则把目标由 $\tau$ 换为诱饵 $\tau'$ 会使其按
$$\frac{x^*(\tau')}{x^*(\tau)}=\Bigl(\frac{\tau'}{\tau}\Bigr)^{1/4}$$
精确漂移；取 $\tau=137.035999084,\ \tau'=100$ ⇒ 漂移因子 $0.92425399$。反之，真正的前瞻声明 $\theta\perp\tau$ 必须对该替换完全不变。该检验把「是否事后反解」变成可机器判定的指纹，无需审阅者凭文本猜测。

**命题 11.5（§3.2 的独立残余）**：§3.2.2 的 $\alpha(4)=(\pi^3/4)C_{norm}$ 需 $C_{norm}^*=4/(\pi^3\tau)\approx9.41403271\times10^{-4}$ 才能命中目标，是另一自由拟合常数；§3.2.1 在 $d=4$ 的 $\hbar c/\ell_P^{4}$ 在 SI 下净长度幂次为 $-1$，未声明普朗克单位无量纲化时量纲不闭合。二者与 §5.1 的 2 自由度共同支持 `Overclaim` 判定。

## 3. 必败见证（不可删除）

**A. 18 组网格全命中**：任意 $(\delta,N,m)$ 均可反解 $x^*$ 命中 $137.035999084$，水平集 3 维、固定 $\delta_1$ 后 2 自由度；单点拟合不构成证据。
**B. $\delta_1$ 惯例的 4 倍杠杆**：$\delta_1=1/2\to1$ 使 $\alpha_{em}\times4$；文本未给出排除竞争核的第一性原理，故硬前置①仍假。
**C. 诱饵目标反解指纹**：$\tau'=100$ 使反解 $x$ 漂移 $0.92425399$ 倍；任何随目标漂移的输入即被判为反解，不得充当前瞻预言。
**D. 边界声明**：本条款仅把硬前置与不可辨识性机器化，**不收口** `RESIDUE-ALPHA-03`，维持 `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1、`eligible_to_promote=false`、`external_receipt_confirmed=false`，并继续把它排除在八条 P0 外部收讫包之外；不得借 `BALANCE-PROTO-10` 或其余 PROTO 连带升级。

## 4. 裁决与残余更新

- `RESIDUE-ALPHA-03`：**维持 `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1**，登记卡补记 `ALPHA-PROTO-11`/§1.16 的四项合取机器门禁与诱饵检验；`receiptConfirmed=false`、`eligible_to_promote=false`，**不新增 `REQ-ALPHA-01.md`**，P0 收讫包仍为八条。
- 机器门禁：`alpha_derivation_gate(delta1_first_principles, ell_c_N_independent, no_target_back_solve, external_receipt_confirmed)` → `OK / UNTESTED / BREAK`，与 D-协议 §1.5 三态一致；当前四项全假 ⇒ `BREAK`。**解锁路径**：先给出排除竞争核的 $\delta_1$ 第一性导出，再由独立图系综测定 $x$、$N$、$m$，通过诱饵目标不变性检验，最后取得外部收讫；缺一仍不得复述 $137$ 口径。

## 5. 复跑与回执

```bash
python framework/alpha_derivation_gate_probe.py --selftest
python framework/alpha_derivation_gate_probe.py --generated-at "1970-01-01T00:00:00Z" --json /tmp/alpha_gate.json
diff -u framework/alpha_derivation_gate_results.json /tmp/alpha_gate.json
python framework/alpha_derivation_gate_probe.py --verify-receipt framework/alpha_derivation_gate_results.json
```

5 探针：P1 弹性律与 $\delta_1$ 四倍律、P2 精确反解与不可辨识性、P3 零自由度判据与 $\delta_1$ 体检、P4 诱饵目标不变性、P5 门禁与残余边界；24 自测；篡改 `eligible_to_promote` 实测 `exit=1`。本条款不改动任何既有探测器、既有回执或物理主张。
