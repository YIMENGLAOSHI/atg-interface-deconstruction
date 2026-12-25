# ADELIC-PROTO-08：TOE 侧全局高度 h(T) 与全位置局部亏损预算

> **编号**：framework 方法论条款（执行 `RESIDUE-ADELIC-01` 内部构造，外部收讫仍为 `false`）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/adelic_height_probe.py` → `framework/adelic_height_results.json`（5/5 探针、22/22 自测、确定性 `core_sha256 = b09ddaaf407893f5209191bb90429d30140a1c6041b61485960ca3d5659519fa`）
> **独立性纪律**：本条款独立立项，**不引用** `RESIDUE-CUT-01` / `RESIDUE-LOCAL-01` 的任何中间结论作支撑；与 `framework/81`、`framework/100` 的 adelic 叙述只作结构对齐，不认领其物理结论。

---

## 1. 目标与三元组报告

ATG 定理 A.1 / 1.3（见 `INTERFACE_DECONSTRUCTION_CHECKLIST.md` §2.2 第 4 行与 `UNIFIED_MATH_TOOLKIT.md` §2.1）要求全局比较以高度作总预算：
$$\sum_v n_v\big(\mathbb E P_v - H\big)\ \le\ \lambda\, h(T),$$
而 `RESIDUE-ADELIC-01` 的 `must_fail_sentence` 是：「TOE 已有可计算的全局 `h(T)` 使局部亏损闭合」→ 原缺构造。本条款在 TOE 侧给出显式、精确可算的 $h(T)$、局部量定义与闭合证明，并按 D-协议 §1.4 报三元组：

| 字段 | 声明 |
|---|---|
| 泛函 | 仿射 Weil 高度 $h(T)=\log\max(\|N\|_\infty,D)$（$T=N/D$ 既约）与亏损 $\kappa(T)=\sum_v(H_v-\mathbb E P_v)$ |
| 规范化协议 | `ADELIC-PROTO-08`：既约清分母 $\gcd(N_{\text{全部}}\cup\{D\})=1$、$M_{\mathbb Q}$ 上 $n_v\equiv1$、$\log^+0:=0$ |
| 误差模型 | 局部—整体亏损预算 $\kappa(T)\le\lambda h(T)$，$\lambda=1$ 显式且渐近锐 |

## 2. 定义：全位置局部量与全局高度

设 $T=(T_\alpha)_{\alpha\in[n]}\in\mathbb Q^n\setminus\{0\}$（TOE 侧有理张量展平，任意 $n\ge1$），写为**既约** $T=N/D$，$N\in\mathbb Z^n$，$D\ge1$，$\gcd(N_1,\dots,N_n,D)=1$。位置集 $M_{\mathbb Q}=\{\infty\}\cup\mathbb P$，归一化 $|x|_p=p^{-v_p(x)}$、$n_v\equiv1$（$\mathbb Q$ 上局部度数）。

| 符号 | 定义 | 说明 |
|---|---|---|
| $H_v(T)$ | $\log\max\big(1,\ \max_\alpha\vert T_\alpha\vert _v\big)$ | 局部参考（高度在位置 $v$ 的拉取） |
| $\mathbb E P_v(T)$ | $\dfrac1n\sum_\alpha \log^+\vert T_\alpha\vert _v$ | 局部期望定价（$\log^+0:=0$） |
| $\ell_v(T)$ | $H_v(T)-\mathbb E P_v(T)\ \ge 0$ | 单位置亏损（由 $\max\ge$ 平均） |
| $h(T)$ | $\sum_{v\in M_{\mathbb Q}} H_v(T)$ | 全局高度 |
| $\kappa(T)$ | $\sum_{v\in M_{\mathbb Q}}\ell_v(T)=h(T)-\sum_v\mathbb E P_v(T)$ | 总局部亏损 |

**命题 2.1（全局高度闭式与有限支集）**：既约条件下，$\infty$ 位 $H_\infty=\log\max(1,\|N\|_\infty/D)$，有限位 $H_p=\mathbf 1_{p\mid D}\,v_p(D)\log p$（$p\nmid D$ 时 $H_p=0$，因 $\min_\alpha v_p(N_\alpha)=0$）；因此
$$h(T)=\log\frac{\|N\|_\infty}{D}\vee 0+\log D=\log\max(\|N\|_\infty,\ D).$$
这是仿射点 $T\in\mathbb Q^n$ 的标准 Weil 高度 $h([T:1])$，非射影不变量：$h(cT)\le h(T)+h(c)$（$h(c)=\log\max(|p_c|,|q_c|)$），整数张量上 $h(T\otimes S)=h(T)+h(S)$ 精确成立。全部位置中的非零贡献仅来自有限集 $\{\infty\}\cup\{p:p\mid D\prod_\alpha N_\alpha\}$，故求和可精确机器计算。

**命题 2.2（主预算不等式）**：因 $\mathbb E P_v\ge0$ 且 $H_v\ge0$，
$$0\ \le\ \kappa(T)\ =\ h(T)-\sum_v\mathbb E P_v(T)\ \le\ 1\cdot h(T),$$
即 ATG 预算式以 $\lambda=1$ 精确闭合。**$\lambda=1$ 渐近锐**：取 $T=(1,\dots,1,M)\in\mathbb Z^n$，则 $h=\log M$、$\sum_v\mathbb E P_v=\tfrac1n\log M$，$\kappa/h=1-\tfrac1n\to1$（$n=8$ 时精确 $0.875$）。

**命题 2.3（标量极限 = 乘积公式）**：$n=1$ 时 $\mathbb E P_v=H_v$ 对每位 $v$，故 $\kappa=0$；这正是经典乘积公式 $\sum_v\log|x|_v=0$ 的退化。$n\ge2$ 时一般 $\kappa>0$，故必须引入 $h(T)$ 作总预算，而不能把局部量直接相乘或相加归零。

## 3. 必败见证（不可删除）

**A. Archimedean-only 预算必败**。宣称「仅用实数侧极大模 $H_\infty(T)=\log\max(1,\|T\|_\infty)$（或任何不依赖分母的实尺度）即可闭合全位置亏损」→ 现假。取见证族
$$T_a=\big(2^{-a},\underbrace{1,\dots,1}_{n-1}\big),\quad n=8,\ a=1,2,4,8.$$
既约分母 $D=2^a$，$\|N\|_\infty=2^a$，故 $H_\infty=0$、$h(T_a)=a\log2$；而 $p=2$ 位 $H_2=a\log2$、$\mathbb E P_2=\tfrac1n a\log2$，$\ell_2=(1-\tfrac1n)a\log2$，其余位亏损为 0，故
$$\kappa(T_a)=\Big(1-\frac1n\Big)a\log 2\ \xrightarrow[a\to\infty]{}\ \infty,\qquad H_\infty(T_a)=0.$$
对任何有限 $\lambda\ge0$，$\kappa(T_a)\le\lambda H_\infty(T_a)$ 均失败；完整 Weil 高度 $h(T_a)=a\log2$ 则以 $\lambda=1$ 闭合（实测比值 $0.875$）。**结论：有限位（分母）贡献不可由实数侧观测替代，这正是 adelic 补全的定量必要性。**

**B. 未声明既约协议的虚高**。取同一张量 $T=(1/2,1,1,1)$，若用未约分表示 $(N'=(2,2,2,2),D'=4)$，则按 $\log\max(\|N'\|_\infty,D')$ 得 $\log4$，比既约值 $\log2$ 虚高 $\log g=\log2$，而 $\ell_v$ 仅依赖 $T_\alpha=N_\alpha/D$ 故不变。因此必须书面声明既约清分母协议，否则预算比值不可跨报告比较。

**C. 与 `RESIDUE-VALUATION-01` 的边界**。混赋值（$Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$）情形下，$h(T)$ 可定量给出分母总预算，但**不恢复**单一赋值余子式下界（既有 $1/16<1$ 见证仍成立）。本条款只为 `valuation_coherence` 提供「带高度预算的受控 adelic 家族」这一合法载体，**不自动收口** `RESIDUE-VALUATION-01`。

## 4. 裁决与残余更新

- `RESIDUE-ADELIC-01`：`Suspended` → **`Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)` / L1**，`receiptConfirmed=false`、`eligible_to_promote=false`（仅余外部收讫；补入 P0 收讫包 `REQ-ADELIC-01.md`）。
- 不改动 `RESIDUE-BALANCE-01`、`RESIDUE-ALPHA-03`、`RESIDUE-VALUATION-01` 的裁决；与 `LOCAL-PROTO-04` / `CUT-PROTO-07` 无连带升级关系。
- 机器门禁：`adelic_height_gate(height_defined, budget_closed, must_fail_verified, external_receipt_confirmed)` → `OK / UNTESTED / BREAK`，与 D-协议 §1.5 三态一致；当前内部齐备、外部收讫缺失 ⇒ `UNTESTED`。

## 5. 复跑与回执

```bash
python framework/adelic_height_probe.py --selftest
python framework/adelic_height_probe.py --generated-at "1970-01-01T00:00:00Z" --json /tmp/adelic.json
diff -u framework/adelic_height_results.json /tmp/adelic.json
python framework/adelic_height_probe.py --verify-receipt framework/adelic_height_results.json
```

5 探针：P1 高度局部分解、P2 主预算与锐性、P3 标量乘积公式极限、P4 Archimedean-only 必败、P5 规范化与次可加性；22 自测；篡改 `external_receipt_confirmed` 实测 `exit=1`。本条款不改动任何既有探测器、既有回执或物理主张。
