# 双误差复合稳定性条款（ERR-PROTO-05）

> **编号**：framework 方法论条目（与 `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.8 §1.10、`GENERALIZED_TWO_ERROR_INTERFACE.md`、`UNIFIED_MATH_TOOLKIT.md` §4 候选 2 配套）
> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/two_error_composition_probe.py` → `framework/two_error_composition_results.json`（5/5 探针、18/18 自测、确定性 `core_sha256 = 28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d`）

---

## 1. 目的：把单一 ε 的复合宣称升为链级相容条款

`UNIFIED_MATH_TOOLKIT.md` §4 候选 2：把 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 的单一 $\varepsilon$ 升为双参数相容条款（一般赋值与理想，不绑定 $2^q$）。D-B 已实测精确层直和超限无界；D-C 已实测单步下界随 $b/q$ 塌缩。本条目处理**复合（多步链）**情形，并给出 `RESIDUE-ERR-01` 解锁条件中的「$b/q\to0$ 算术稳定性条款」。

## 2. 定义与复合预算律

**定义 2.1（嵌套分解链）**：链 $Y_0=Y \xrightarrow{\text{step }1} Y_1=Z_1 \xrightarrow{\text{step }2} \cdots \xrightarrow{\text{step }k} Y_k=Z_k$，每步满足
$$Y_{i-1}=Z_i+G_i+L_i,\quad Z_i\in\pi^{-b_i}\mathcal O,\ G_i\in\pi^{q_i}\mathcal O,\ \|L_i\|_F\le\epsilon_i\|Y_{i-1}\|_F .$$

**命题 2.2（复合预算律）**：嵌套代入（$Z_{i-1}=Z_i+G_i+L_i$ 逐层展开）给出
$$Y=Z_k+\underbrace{\textstyle\sum_i G_i}_{G_{\rm comp}}+\underbrace{\textstyle\sum_i L_i}_{L_{\rm comp}},$$
故复合分解**本身就是一个合法的单步分解**，Theorem 2.1 只需应用一次，复合预算为：

| 复合量 | 取值 | 依据 |
|---|---|---|
| $b_c$（粒度） | $b_k$（**末步**粒度） | $Z_{\rm comp}=Z_k\in\pi^{-b_k}\mathcal O$ |
| $q_c$（整除地板） | $\min_i q_i$（**链上最粗**地板） | $v(\sum_i G_i)\ge\min_i v(G_i)$（赋值可加性） |
| $\epsilon_c$（分析预算） | $\le\Gamma\sum_i\epsilon_i$ | 三角不等式 + 链范数控制 $\|Y_i\|\le\Gamma\|Y\|$（须声明 $\Gamma$） |

**推论（复合下界）**：$R\ \ge\ (1-\epsilon_c^2)\,r\,\dfrac{q_c-\log_{|\pi|}(1+\epsilon_c/\sqrt{1-\epsilon_c^2})}{q_c+b_c}$。
**禁止**用逐步比值 $\max_i(b_i/q_i)$ 外推复合下界：C3 实测见证链 $[(1,10),(100,1000)]$ 天真外推值高于真复合下界。

## 3. 链比值律与必败见证

**定义 3.1（链比值）**：$\delta_{\rm chain}:=b_k/\min_i q_i$。

**命题 3.2（每步相容 ⇏ 链相容）**：
- 见证 1：$[(b_1,q_1),(b_2,q_2)]=[(1,10),(100,1000)]$。每步比值均为 $0.1$，链比值 $=100/10=10$，**放大 100 倍**。
- 见证 2（三步）：$[(1,8),(10,80),(1000,100)]$。每步最大 $10$，链比值 $125$。
- 网格反例存在性：非单调地板参数网格（如 $[(1,8),(1,16),(50,16)]$ 等）实测多处 $\delta_{\rm chain}>\max_i(b_i/q_i)$。

**命题 3.3（单调地板充分条件）**：若地板单调不增 $q_1\ge q_2\ge\cdots\ge q_k$（**禁止中途收紧地板后再取深分母**），则 $\min_i q_i=q_k$，故
$$\delta_{\rm chain}=\frac{b_k}{q_k}\le\max_i\frac{b_i}{q_i}.$$
参数网格（$q\in\{[8],[8,6],[16,12,8],[32,16,8,4],[10,10,10]\}\times b$ 组合）全部验证通过。

**命题 3.4（$b/q\to0$ 链稳定性）**：每步 $b_i/q_i\to0$ **且**地板单调不增 $\ \Rightarrow\ \delta_{\rm chain}\le\max_i(b_i/q_i)\to0$。此即 `RESIDUE-ERR-01` 要求的算术稳定性条款。**只有两条件合取才稳定**；缺单调地板时 $b/q\to0$ 逐步成立而链比值可任意大（见证 1）。

## 4. 赋值一致性在复合中的强化

混赋值链（step 1 用 $\pi_1$、step 2 用 $\pi_2$）比单步混用更脆弱：$G_1\in\pi_1^{q_1}\mathcal O$、$G_2\in\pi_2^{q_2}\mathcal O$ 的和**没有任何公共整除地板**。精确见证：$4\cdot(-2)+9\cdot1=1$、$8\cdot17+27\cdot(-5)=1$——复合残差可取到 $\pm1$，地板塌到 0；同赋值对照 $28+40=68$ 仍在 $2^2$ 内。故 `valuation_coherence` 在复合情形是**链级全称要求**，不是逐步要求。

## 5. 条款 ERR-PROTO-05（链级四字段，写入 D-协议 §1.10）

凡宣称「$k$ 步粗粒化链保持秩下界」，不得只报每步三元组 $(\epsilon_i,b_i,q_i)$；须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `floor_law` | 书面声明复合 $(b_c,q_c)=(b_k,\min_i q_i)$，复合分解按命题 2.2 一次性应用下界 | 用逐步比值外推复合下界 |
| `monotone_floors` | 声明地板单调不增，或显式报 $\delta_{\rm chain}$ 数值 | 中途收紧地板后取深分母（见证 1） |
| `norm_control` | 声明链范数控制常数 $\Gamma$ | 无 $\Gamma$ 时 $\epsilon_c$ 上界不成立（记 `UNTESTED`） |
| `total_budget` | 报复合一次性下界 $R\ge(1-\epsilon_c^2)r\frac{q_c-c_c}{q_c+b_c}$ | 「逐步不塌缩 ⇒ 链不塌缩」全称宣称（`BREAK`） |

裁决动词 `OK / UNTESTED / BREAK`：`monotone_floors`（或 $\delta_{\rm chain}\le\delta_{\rm max}$）不成立即 `BREAK`；`norm_control` 缺失记 `UNTESTED`；全真且 $\delta_{\rm chain}\le\max_i(b_i/q_i)$ 方可 `OK`。机器门禁见 `two_error_composition_probe.py` 的 `composition_gate()`（S15/S16/S17 已知答案）。

## 6. TOE 实例化与裁决

**C5 仿真**（$8\times8$、$r=3$、$m=2$、Fraction 全程精确）：

| 链 | $(b)$ | $(q)$ | $\delta_{\rm chain}$ | $\max\delta_i$ | 判定 |
|---|---|---|---|---|---|
| C5-A 可容许 | $1,2,3$ | $6,5,4$ | $3/4$ | $3/4$ | `OK` |
| C5-B 不可容许 | $1,1,100$ | $10,20,30$ | $10$ | $10/3$ | `BREAK` |

两链复合分解恒等式 $Y=Z_k+\Sigma G_i+\Sigma L_i$ 均精确成立；C5-B 的复合地板被**早期粗步**（$q_1=10$）锁定，末步深分母 $b_3=100$ 直接打穿链预算。

**RESIDUE-ERR-01 收口**：算术稳定性条款（命题 3.3 + 3.4）已书面声明并机器复核 → `verdict: Reconciled(ERR-PROTO-05 条款已书面声明)`；`level=L1`、`receiptConfirmed=false`、`eligible_to_promote=false`（解锁仅余外部收讫）。**边界**：本条款覆盖算术面（$b/q$）；分析面误差随链长累积（$\epsilon_c\le\Gamma\sum\epsilon_i$）是预算不等式而非消失定理，不构成对任何物理推导的背书。

## 7. 与既有文件的关系

- `GENERALIZED_TWO_ERROR_INTERFACE.md`：单步双赋值接口与 `valuation_coherence` 字段；本条目是其**链级**延伸，互不覆盖；
- `interface_deconstruction.py` D-C：单步下界数值表（S9 回归锚 $b=0\to7.910$、$b=24\to1.977$）；
- `UNIFIED_MATH_TOOLKIT.md` §4 候选 2：本条目为其执行结果；候选 3（$\lambda_2$ soft-max 拼接预算）仍未执行；
- `atg_axiom_check.py`：A1/A3 候选泛函判定；与本条目独立。
