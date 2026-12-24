# VALUATION-PROTO-09：赋值相容性、有效整除增益与受控 adelic 家族

> **编号**：framework 方法论条款（执行 `RESIDUE-VALUATION-01` 内部书面声明，对应 D-协议 §1.14 `VALUATION-COHERENCE-ADMISSIBILITY`，外部收讫仍为 `false`）
> **版本**：v1.0 · **日期**：2026-12-24 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/valuation_coherence_probe.py` → `framework/valuation_coherence_results.json`（5/5 探针、20/20 自测、确定性 `core_sha256 = 53808d3d611d545a8f3847c3b809450954a792cf72492e2c3e8996c24a777924`）
> **独立性纪律**：本条款独立立项，**不引用** `CUT-PROTO-07` / `LOCAL-PROTO-04` 的中间结论；仅与 `ADELIC-PROTO-08` 的 $h(T)$ 作正交性对照，不认领 ATG 的 $w/P$ 数值结论，不触碰 `RESIDUE-ALPHA-03` / `RESIDUE-BALANCE-01`。

---

## 1. 目标与三元组报告

D-协议 §1.8 第六字段 `valuation_coherence` 要求：双误差的代数面必须由**单一离散赋值**或**带高度预算的受控 adelic 家族**控制；`RESIDUE-VALUATION-01` 的 `must_fail_sentence` 是「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ 现假（$1/16<1$）。本条款把「什么才算相容、混赋值到底在哪一步塌缩、高度预算能替什么不能替什么」写成可机器复核的书面声明，并按 §1.7 报三元组：

| 字段 | 声明 |
|---|---|
| 泛函 | 分母位置有效整除增益 $\gamma_{v_b}(G)=\min_{i,j}v_{v_b}(G_{ij})$ 与统一下界 $B_m(\epsilon,b,q_{\rm eff},r)$ |
| 规范化协议 | `VALUATION-PROTO-09`：显式声明分母位置 $v_b$、整除位置 $v_q$ 与既约清分母；位置集配对 $S_b\cap S_q\neq\emptyset$ |
| 误差模型 | 双误差 $(\epsilon,b,q_{\rm eff})$，其中 $q_{\rm eff}=\gamma_{v_b}(G)$；链级按 `ERR-PROTO-05` 复合地板律 $(b_c,q_c)=(b_k,\min_i q_i)$ |

## 2. 定义与命题

设 $Y=Z+G+E\in\mathbb Q^{s\times s}$，$Z$ 承载分母误差、$G$ 承载整除误差、分析面 $\|E\|_F\le\epsilon\|Y\|_F$（$\epsilon<1$）。记分母位置 $v_b$ 的素元为 $p$，即 $Z\in p^{-b}\mathbb Z^{s\times s}$（$b\ge0$）；整除位置 $v_q$ 的素元为 $\ell$，即 $G\in\ell^{q}\mathbb Z^{s\times s}$（$q\ge1$）。

**定义 2.1（有效整除增益）**：在分母位置 $v_b$ 上，$G$ 的实际整除增益为
$$\gamma_{v_b}(G)\ :=\ \min_{i,j} v_{v_b}(G_{ij}).$$
若 $p=\ell$，则 $\gamma_{v_b}(G)\ge q$（同赋值，增益有效）；若 $p\neq\ell$，则 $\ell$ 是 $v_b$-单位，$\gamma_{v_b}(G)=0$（增益归零，与 $q$ 大小无关）。

**命题 2.2（有效增益律 = 载体独立性的精确边界）**：ATG Theorem 2.1 / `GENERALIZED_TWO_ERROR_INTERFACE.md` 命题 2.2 的下界公式中，整除阶 $q$ **必须替换为分母位置的有效增益 $q_{\rm eff}=\gamma_{v_b}(G)$**：
$$R\ \ge\ B_m(\epsilon,b,q_{\rm eff},r)\ =\ (1-\epsilon^2)\,r\,\frac{q_{\rm eff}-c_m}{q_{\rm eff}+b},\qquad c_m=\log_m\!\Bigl(1+\frac{\epsilon}{\sqrt{1-\epsilon^2}}\Bigr),$$
其中整数基 $m\ge2$（$m=|\pi|$）。机制对载体 $m\in\{2,3,5,7\}$ 独立，但**不独立于位置配对**：$q_{\rm eff}=q>0$ 时成立且随 $b/q\to0$ 稳定；$q_{\rm eff}=0$ 时 $B_m=0$，余子式正下界消失。实测锚点：$m=2,\epsilon=0.05,b=0,q_{\rm eff}=8,r=8$ ⇒ $B_2=7.90970083$，且对 $b\in\{0,2,4,8,12,24\}$ 单调不增并恒 $\le r$，$q\to10^4$ 时趋于 $(1-\epsilon^2)r$。

**命题 2.3（混赋值崩溃律）**：$p\neq\ell$ 时，代数格为 $p^{-b}\mathbb Z+\ell^{q}\mathbb Z=p^{-b}\mathbb Z$（因 $\gcd(1,p^b\ell^q)=1$），其最小正元素恒为 $p^{-b}$，与 $q$ 无关；故 $q$ 的任何增大都不能补偿分母位置上的零增益。既有 `GENERALIZED_TWO_ERROR_INTERFACE.md` 命题 2.3 的界 $\ell^{q(s-R)}/p^{bR}$ 在整数条件 $p^{bR}>\ell^{q(s-R)}$（即 $bR>q(s-R)\log_p\ell$）下 $<1$，迹反证失效。锚点 $p=2,\ell=3,q=1,b=4,s=R=1$：$1/16<1$。

**定义 2.4（受控 adelic 家族）**：设分母位置集 $S_b$、整除位置集 $S_q$ 为 $M_{\mathbb Q}$ 的有限子集。称该家族**赋值相容**，当且仅当存在公共位置 $v_*\in S_b\cap S_q$，且在该位置声明单调地板与相容速率 $\delta_*=b_*/q_*\to0$；其余位置的不兼容只能由 `ADELIC-PROTO-08` 的全局高度 $h(T)$ 封顶，不得拿来替代 $v_*$ 的整除增益。链级总账按 `ERR-PROTO-05` 命题 2.2 一次性应用命题 2.2：$(b_c,q_c)=(b_k,\min_i q_i)$；地板非单调时「每步 $0.1$、链 $10$」见证 $(1,10),(100,1000)$ 仍成立。

**命题 2.5（高度预算与余子式下界正交）**：取同高度 $h=\log 6$ 的两实例 $T_{\rm coh}=(1/2,\dots,1/2,3)$（分母位置集 $\{2\}$）与 $T_{\rm inc}=(1/6,\dots,1/6)$（分母位置集 $\{2,3\}$）。两者均满足 `ADELIC-PROTO-08` 的 $\kappa\le1\cdot h(T)$，但 $\gamma_2(G)$ 分别为 $q$ 与 $0$。故标量 $h(T)$ **不是** `valuation_coherence` 的充分统计量：高度闭合与余子式正下界是两件独立的事，这正是 `ADELIC-PROTO-08` §3.C 所述「$h(T)$ 给分母总预算但不恢复单一赋值下界」的定量版本。

## 3. 必败见证（不可删除）

**A. 混赋值 $2^{-b}/3^{q}$**。$Z=2^{-4}$、$G=3^{1}$ ⇒ $\gamma_2(G)=0$、$B_2=0$、最小正格步长 $1/16<1$。扩展至 $(p,\ell)\in\{(2,3),(3,2),(2,5),(5,3)\}$、$b\in\{2,4,8\}$ 全部崩溃。必败句：「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ 现假。

**B. 仅报标量 $h(T)$ 而不声明位置配对**。命题 2.5 两个同高度实例给出一正一零的有效增益，证明「$h(T)$ 已定义且 $\kappa\le h$」不足以支撑余子式下界，也不得作为 `§1.8 valuation_coherence` 的替代证据。

**C. 边界声明**。本条款不改动 `RESIDUE-ALPHA-03`（$\delta_1$ 第一性导出硬前置未满足）、`RESIDUE-BALANCE-01`（降级）与 `RESIDUE-NORM-02`（§5.1 $\alpha$ 口径复核待）；与 `LOCAL-PROTO-04` / `CUT-PROTO-07` 无连带升级关系。

## 4. 裁决与残余更新

- `RESIDUE-VALUATION-01`：`BREAK(valuation_coherence)` / L1 → **`Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)` / L1**，`receiptConfirmed=false`、`eligible_to_promote=false`（仅余外部收讫；补入 P0 收讫包 `REQ-VALUATION-01.md`）。内部收口的含义是「崩溃机制已定位且书面声明、必败见证已机器复核」，**不是**宣称混赋值可以恢复下界。
- 机器门禁：`valuation_coherence_gate(single_place_coherence, adelic_height_budget, rate_verified, must_fail_verified, external_receipt_confirmed)` → `OK / UNTESTED / BREAK`，与 D-协议 §1.5 三态一致；当前内部四项齐备、外部收讫缺失 ⇒ `UNTESTED`。

## 5. 复跑与回执

```bash
python framework/valuation_coherence_probe.py --selftest
python framework/valuation_coherence_probe.py --generated-at "1970-01-01T00:00:00Z" --json /tmp/valuation.json
diff -u framework/valuation_coherence_results.json /tmp/valuation.json
python framework/valuation_coherence_probe.py --verify-receipt framework/valuation_coherence_results.json
```

5 探针：P1 有效整除增益律、P2 统一载体下界与单调性、P3 混赋值崩溃锚点、P4 高度预算正交性、P5 受控 adelic 家族总账与门禁；20 自测；篡改 `external_receipt_confirmed` 实测 `exit=1`。本条款不改动任何既有探测器、既有回执或物理主张。
