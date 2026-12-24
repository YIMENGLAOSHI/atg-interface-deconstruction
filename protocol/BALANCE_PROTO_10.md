# BALANCE-PROTO-10：候选链空间先验、ATG 平衡条件与选择偏倚崩溃律

> **编号**：framework 方法论条款（执行 `RESIDUE-BALANCE-01` 内部书面声明，对应 D-协议 §1.15 `COINCIDENCE-BALANCE-ADMISSIBILITY`，外部收讫仍为 `false`）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/balance_budget_probe.py` → `framework/balance_budget_results.json`（5/5 探针、27/27 自测、确定性 `core_sha256 = 85c76336cb49e3531583eccb8fc9e6f41bf92979dbc67f7cd0dbff8c481b6718`）
> **独立性纪律**：本条款独立立项，**不引用** `CUT-PROTO-07` / `ADELIC-PROTO-08` / `VALUATION-PROTO-09` 的中间结论；**不触碰** `RESIDUE-ALPHA-03` 的 $\delta_1$ 第一性原理导出硬前置，不重建、不背书 `framework/101` 的 $137.036$ 数值推导，不认领任何物理数值结论。

---

## 1. 目标与三元组报告

`RESIDUE-BALANCE-01` 的被审主张是：`framework/101_fine_structure_constant_derivation.md` 中辛几何 CS 层级 $n_{\rm CS}=137$、NCG $\eta$ 谱流 $137.036$、Adelic 素数截断 $p_{\max}=137$ 三条链汇合「把 $\alpha^{-1}=137$ 的巧合概率压到不可能」。D-协议 §4.2 已拆解其隐含假设：存在**已枚举的候选链空间**、**归一化先验**、**共轭均摊规则**，且三条链**不是按目标值 $137$ 事后选取**。本条款把这四项要求与 ATG 绝对谱高度的平衡条件写成可机器复核的定量书面声明，并按 §1.7 报三元组：

| 字段 | 声明 |
|---|---|
| 泛函 | 枚举链空间 $\mathcal C$ 上的线质量分布 $\mu$ 与平衡比 $\beta(\mu)=\max_i\mu_i$、绝对谱高度 $h_\infty(\mu)=-\log_2\beta(\mu)$ |
| 规范化协议 | `BALANCE-PROTO-10`：声明三元组 $(\mathcal C,\pi,m)$ + 等权链汇总 + 目标窗口 $\mathcal L_t(\tau)$ + 全空间高度预算 |
| 误差模型 | 目标容差窗口 $\tau$ 内的命中质量 $\mu(\mathcal L_t)$ 与巧合代价 $h_t=-\log_2\mu(\mathcal L_t)$；先验与均摊规则在见目标值**之前**固定 |

**必败句**（与 D-协议 §4.2 登记卡逐字一致）：「不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 $\alpha^{-1}$ 落在 $137\pm0.001$」→ **现假**。

## 2. 定义与命题

设候选链空间为有限有序整数线集 $\mathcal C=\{c_{\min},c_{\min}+1,\dots,c_{\max}\}$，$N=|\mathcal C|$。

**定义 2.1（声明三元组）**：一次「巧合概率」比较必须同时交出
$$(\mathcal C,\ \pi,\ m),\qquad \pi_i\ge0,\ \sum_{i=1}^N\pi_i=1,\qquad m_j=(m_{j,1},\dots,m_{j,N}),\ m_{j,i}\ge0,\ \sum_i m_{j,i}=1,$$
其中 $\pi$ 是先验分布，$m_j$ 是第 $j$ 条声明链把自身质量均摊（共轭）到 $\mathcal C$ 各线的规则。给定链权重 $w_j\ge0$、$\sum_jw_j=1$，汇总线质量为 $\mu_i=\sum_j w_j m_{j,i}$（$\sum_i\mu_i=1$）。缺任一项即 `UNTESTED/BREAK`，**巧合概率记作未定义**，不得报数值。

**定义 2.2（ATG 平衡条件与绝对谱高度）**：
$$\beta(\mu)\ :=\ \max_{1\le i\le N}\mu_i,\qquad h_\infty(\mu)\ :=\ -\log_2\beta(\mu),\qquad H(\mu)\ :=\ -\sum_i\mu_i\log_2\mu_i.$$
平衡条件为 $\beta(\mu)\le\tfrac12$，等价于 $h_\infty(\mu)\ge1$ bit（任一直线承载质量不超过总质量一半）。永远有 $h_\infty(\mu)\le H(\mu)\le\log_2N$；均匀先验 $\pi_i=1/N$ 取等号 $h_\infty=H=\log_2N$，点质量 $\mu=\delta_{i_t}$ 取 $\beta=1$、$h_\infty=0$。全局比较的预算是**全空间高度** $h_\infty(\mu)$，而不是三条报告数值的接近度 $\Delta=\max_j|v_j-t|$。

**定义 2.3（目标窗口与巧合代价）**：对目标 $t$ 与容差 $\tau$，命中窗口 $\mathcal L_t(\tau)=\{i:|c_i-t|\le\tau\}$，窗口线数 $s=|\mathcal L_t|$，命中质量 $\mu_t=\sum_{i\in\mathcal L_t}\mu_i$，巧合代价 $h_t=-\log_2\mu_t$（$\mu_t=0$ 记无穷代价）。若平衡成立且 $s=1$，则 $\mu_t\le1/2$、$h_t\ge1$ bit。

**命题 2.4（有限空间天花板 = 「不可能巧合」的定量否证）**：在声明三元组 $(\mathcal C,\pi,m)$ 下，均匀先验命中 $s$ 条线的代价恒为
$$h_t=\log_2\frac{N}{s}\ \le\ \log_2 N .$$
因此任何**有限**前瞻枚举给出的巧合代价都有上界；「把巧合概率压到不可能」只有在 $N$ 随声明空间无界增长且先验不集中时才有渐近意义，绝不能由三条事后挑出的数值接近推断。示意枚举 $\mathcal C=\{100,\dots,200\}$（$N=101$）：$\tau=0$ 时 $h_t=\log_2101=6.65821148$ bit；$\tau=1$（$s=3$）时 $h_t=\log_2(101/3)=5.07324898$ bit。

**命题 2.5（选择偏倚崩溃律）**：设 $k$ 条等权链中 $s$ 条按目标值 $t$ 事后反解（$m_j=\delta_{i_t}$），其余 $k-s$ 条前瞻均匀覆盖 $N$ 条线，则
$$\mu_t\ =\ \frac{s}{k}+\frac{k-s}{kN},\qquad \beta(\mu)\ \ge\ \mu_t .$$
存在有限 $N$ 使平衡条件成立，当且仅当 $2s<k$，且此时
$$N\ \ge\ N_{\min}(k,s)\ =\ \left\lceil\ \frac{2(k-s)}{k-2s}\ \right\rceil .$$
证明：$\frac{s}{k}+\frac{k-s}{kN}\le\frac12\iff \frac{k-s}{kN}\le\frac{k-2s}{2k}$；$k-2s\le0$ 时左端对一切有限 $N$ 严格大于 $1/2$。锚点：$k=3,s=1\Rightarrow N_{\min}=4$；$k=3,s=0\Rightarrow N_{\min}=2$；$k=5,s=2\Rightarrow N_{\min}=6$（恰取 $\beta=1/2$）；**$k=3,s=2\Rightarrow$ 无有限 $N$**。

**命题 2.6（独立性可加 vs 相关性塌缩）**：$k$ 条**前瞻独立**链各自均匀覆盖 $N$ 条线时，联合命中同一目标线的质量为 $N^{-k}$，代价 $h=k\log_2N$ 对 $k$ 严格可加（$N=101,k=1,2,3$ ⇒ $6.65821148/13.31642297/19.97463445$ bit）。该乘法律是**已声明联合枚举**的性质，不是三个报告数值的性质：一旦链间共享目标选择（$s=k$），联合命中质量塌缩为 $1$、代价 $0$ bit。故「三条链吻合」的显著性取决于链是否独立且前瞻声明，而非"$3$ 这个数字"。

## 3. 必败见证（不可删除）

**A. 五项声明全缺（`framework/101` 体检）**：`framework/101` 未给出 $\mathcal C$、$\pi$、$m$，且 $p_{\max}=137$、$n_{\rm CS}=137$ 直接取目标整数值；五项内部条件全为 `false` ⇒ 门禁 `BREAK`，巧合概率未定义。文本以「APS 指标定理 / Connes 循环上同调 / Bhatt–Scholze 棱镜上同调」说明不同上同调理论的存在性，并不蕴含数值同等于 $137$（D-协议 §4.2「名词互相推出」结构）。

**B. 两条目标反解链击穿任意有限枚举**：示意模型 $\mathcal C=\{100,\dots,200\}$（$N=101$），$k=3$ 中 $s=2$ 条按 $t=137$ 反解、$1$ 条前瞻均匀，则 $\mu_t=\tfrac23+\tfrac1{303}=\tfrac{203}{303}\approx0.669966997>1/2$，$\beta>1/2$ ⇒ `BREAK(平衡条件)`，$h_t\approx0.57783807$ bit；$N$ 取 $1,2,10,101,10^6$ 全部击穿。三链全反解时 $\beta=1$、$h_t=0$。**增加按目标挑选的链不降低巧合代价，反而摧毁平衡。**

**C. 数值接近度不是高度**：报告值 $137.0$、$137.036$、$137.036$ 的最大接近误差仅 $0.036$，但在见证 B 的分布下 $\beta=203/303>1/2$、$h_t<1$ bit。精细数值吻合不能替代全空间平衡与绝对谱高度预算。

**D. 边界声明**：本条款仅书面声明巧合概率的合法载体与崩溃机制，**不宣称** `framework/101` 的三链汇合主张成立，也**不触碰** `RESIDUE-ALPHA-03`。`framework/101` 的当前状态仍为 `Circular-Pending` / L1、`balance_status_on_101 = BREAK(平衡条件未满足)`。

## 4. 裁决与残余更新

- `RESIDUE-BALANCE-01`：`Circular-Pending`（降级）/ L1 → **`Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)` / L1**；`balance_status_on_101 = BREAK(平衡条件未满足)`，维持 `eligible_to_promote=false`（五项合取中 `chain_space_enumerated`、`prior_weights_declared`、`mass_equalization_defined`、`!target_value_used_in_selection`、`external_receipt_confirmed` 在 `framework/101` 上均未满足），并补入 P0 收讫包 `REQ-BALANCE-01.md`。内部收口仅表示「判据与必败见证已书面声明并机器复核」，**不是**把原三链汇合主张升格为推导或独立预言。
- 机器门禁：`balance_gate(chain_space_enumerated, prior_weights_declared, mass_equalization_defined, balance_satisfied, target_value_not_used_in_selection, external_receipt_confirmed)` → `OK / UNTESTED / BREAK`，与 D-协议 §1.5 三态一致；内部五项齐备但外部收讫缺失 ⇒ `UNTESTED`，`framework/101` 当前体检 ⇒ `BREAK`。

## 5. 复跑与回执

```bash
python framework/balance_budget_probe.py --selftest
python framework/balance_budget_probe.py --generated-at "1970-01-01T00:00:00Z" --json /tmp/balance.json
diff -u framework/balance_budget_results.json /tmp/balance.json
python framework/balance_budget_probe.py --verify-receipt framework/balance_budget_results.json
```

5 探针：P1 声明三元组与绝对谱高度、P2 平衡条件与有限空间天花板、P3 选择偏倚崩溃律、P4 独立性可加 vs 相关性塌缩、P5 门禁三态与 `framework/101` 体检；27 自测；篡改 `external_receipt_confirmed` 实测 `exit=1`。本条款不改动任何既有探测器、既有回执或物理主张。
