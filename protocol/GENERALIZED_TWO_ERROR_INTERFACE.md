# 一般双赋值定价接口：从 ATG 载体剥离出的 TOE 通用条款

> **编号**：framework 方法论条目（与 `UNIFIED_MATH_TOOLKIT.md`、`INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.2 配套）
> **版本**：v1.1 · **日期**：2026-12-23 · **状态**：ACTIVE（纯数学内部方法论；非物理理论主张）
> **可复跑工件**：`framework/generalized_two_error_interface.py` → `framework/generalized_two_error_results.json`（4/4 演练、11/11 自测、确定性 `core_sha256 = 7c6749f1a3ef9043971e87d30b838bc5a9e25006df907f10cb29d8804bde9b3a`）

---

## 1. 目的：取机制，不取算术载体

`UNIFIED_MATH_TOOLKIT.md` §4 提出的下一句是：把 ATG 的「双赋值定价」从素数 2、平面点配置与算术高度中剥离，提炼成一般接口，再在 TOE 已有结构上实例化。本条目完成这一步并给出定量裁决。

ATG 的 Theorem 2.1 与 1.1 表面绑定 $2^q\mathbb Z$；但其证明实际只用到**单一离散赋值的可加性** $v_\pi(xy)=v_\pi(x)+v_\pi(y)$，以及分析侧 Frobenius 范数的奇异值界。因此载体可从素数 2 换为任意离散赋值环 $(\mathcal O,\pi)$。

## 2. 抽象定义

**定义 2.1（双赋值定价接口）**：一个三元组 $\mathcal G=(\mathcal V,\,H,\,\mathcal E)$，其中

- $\mathcal V$ 是**受控赋值族**：单一离散赋值 $v_\pi$（同余载体 $\pi^q\mathcal O$、分母载体 $\pi^{-b}\mathcal O$），或带高度预算 $h$ 的受控 adelic 家族；
- $H$ 是**可加定价泛函**，满足三公理：积可加 $H(X\otimes Y)=H(X)+H(Y)$、限制不增 $X\le Y\Rightarrow H(X)\le H(Y)$、直和 soft-max $H(X\oplus Y)\le\max(H(X),H(Y))+\Delta\log 2$；
- $\mathcal E=(\epsilon,b,q,\text{rate})$ 是**双误差预算**：分析面 $\|L\|_F\le\epsilon\|Y\|_F$ + 代数面 $Z\in\pi^{-b}\mathcal O,\ G\in\pi^q\mathcal O$，并附显式相容速率 $b/q\to0$。

**命题 2.2（载体独立性）**：设 $Y$ 的某 $r$ 阶余子式在分解 $Y=Z+G+L$ 下满足上述双误差条件。ATG Theorem 2.1 的「整除给小行列式下界 + 奇异值给上界」论证逐字适用于任意离散赋值 $(\mathcal O,\pi)$，得
$$R\ \ge\ (1-\epsilon^2)\,r\,\frac{q-\log_{|\pi|}\!\big(1+\epsilon/\sqrt{1-\epsilon^2}\big)}{q+b}$$
（整数基 $m\ge2$ 时 $|\pi|=m$，$\log_{|\pi|}=\log_m$）。即：**双误差机制的效力不依赖素数 2，只依赖赋值的可加性与相容速率**。探测器 `G-A` 对 $m\in\{2,3,5,7\}$、$b/q\in[0,3]$ 数值复核：界始终 $\le r$ 且随 $b/q$ 单调下降。

**命题 2.3（不兼容赋值崩溃，负对照）**：若分母与整除由互不相容赋值控制（如 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$），则最小正余子式下界为 $3^{q(s-R)}/2^{bR}$，不再受单一赋值幂次约束；当 $bR>q(s-R)\log_2 3$ 时可 $<1$，迹反证失效。具体实例 $q=1,b=4,s=R=1$ 得 $1/16<1$。

因此「取机制不取载体」**不是**把任意两类误差都放进双赋值条款，而必须保留 `valuation_coherence`：统一赋值或受控 adelic 家族。这已固化为 D-协议 §1.8 的第六字段与门 `two_error_gate_v22()`。后续 `framework/VALUATION_PROTO_09.md`（D-协议 §1.14）进一步定位断点：命题 2.2 中的 $q$ 须替换为分母位置有效增益 $q_{\rm eff}=\gamma_{v_b}(G)$，同赋值时 $q_{\rm eff}=q$、混赋值时 $q_{\rm eff}=0$；并由 $\kappa\le h(T)$ 的高度预算正交性证明标量高度不能替代位置配对声明。

## 3. TOE 三道已有接口的实例化与定量裁决

| 演练 | 被实例化接口 | 实测结果 | 裁决 |
|---|---|---|---|
| **G-A** | 精确层→近似的赋值载体（一般 $m$/π） | $m=2,3,5,7$ 下界随 $b/q$ 单调且 $\le r$；$2^{-4}$ 与 $3^1$ 混用最小余子式 $1/16<1$ | **OK（同赋值）** / **BREAK（混用）** → `RESIDUE-VALUATION-01` |
| **G-B**（历史缺陷） | `framework/03` 未口径化的 $C(v)=\sum_{k\ge2}\lambda_k\vert \phi_k(v)\vert ^2$ | P3/K3/C4/K1_3 四图上 Jacobi 谱分解（残差 $<2.2\times10^{-14}$）给出 $\sum_{k\ge2}\lambda_k\phi_k(v)^2=\deg(v)$；而按定义 1.2.1 取 $w=1,\delta=1/(1+d^2)$ 得 $\deg(v)/2$，**严格差因子 2**；定理 1.3.2 的 $\sum_v C(v)=\mathrm{Tr}(D)=2\vert E\vert $ 同理失败 | **BREAK(规范化协议)** → `RESIDUE-NORM-02` |
| **G-B2**（修复复核） | NORM-PROTO-03 下定理 1.3.2/1.3.3/1.3.4 | P3/K3/C4/K1_3/K3_weighted 五图口径 Q/W 全一致（误差 $<10^{-8}$）；旧未口径化 Fiedler 不等式 5/5 失败 | **OK（内部收口）**，`RESIDUE-NORM-02 → Reconciled`；§5.1 下游口径依赖仍悬置 |
| **G-C** | 谱不变量排名的规范化依赖（C-009/C-011） | 引用 `degeneracy-phase-study` 已提交 1044 图数值：平衡分位 LAM2 0.6092 > TRANS 0.5920；kmeans 均值 LAM2 0.6187 < TRANS 0.6317，排名翻转；方法差 0.0172 / 0.0330 均大于最大种子波动 0.0048 | **BREAK(λ₂ 无条件最优)**，须带码本条件引用 |

### 关于 G-B 的诚实边界与修正

因子 2 不是「TOE 理论被否证」，而是**字面定义之间缺少规范化协议声明**。需要更正上一版的一句草率表述：单取 $w(u,v)=2$ **不能**消除因子 2——它同时放大定义 1.2.1 与 $A_{ij}=w(i,j)$ 两侧，比值仍为 $1/\delta_1=2$；真正的原因只有邻域衰减核 $\delta_1=1/(1+d_G^2|_{d=1})=1/2$。修复必须显式给出换算或重定 $\delta$：

- **口径 Q（电荷加权）**：$\tilde A_{ij}=w(i,j)\delta(i,j)$、$\tilde D_{ii}=C(v)$、$\tilde L=\tilde D-\tilde A$；
- **口径 W（纯权重，定义 1.3.1 原口径）**：$A_{ij}=w(i,j)$、$D_{ii}=\deg_w(v)$、$L=D-A$；
- **换算**：无自环时 $\delta\equiv\delta_1=\tfrac12$ 在全部边上为常数，故 $\tilde L=\delta_1 L$、$\tilde\lambda_k=\delta_1\lambda_k$、$\tilde\phi_k=\phi_k$。

**NORM-PROTO-03** 已写入 `framework/03_mathematical_framework.md` §1.2，并同步修订定理 1.3.2（$\langle C\rangle=\frac1n\mathrm{Tr}(\tilde D)=\frac{\delta_1}{n}\mathrm{Tr}(D)$）、1.3.3（修正原证明中不正交的错误取法，改为 $x_{v_*}=-(n-1)$、其余 $x_j=1$，得 $\tilde\lambda_2\le\frac{n}{n-1}\min C\Leftrightarrow\lambda_2\le\frac{2n}{n-1}\min C$）与 1.3.4（口径 Q 无因子、口径 W 带 $\delta_1$）。探测器新增 **G-B2** 在 P3 / K3 / C4 / K1_3 / K3_weighted 五图上复算三定理，谱残差与口径误差均 $<10^{-8}$；并以「未口径化的旧 Fiedler 不等式 $\lambda_2\le\frac{n}{n-1}\min C$ 必失败」作负对照（5/5 失败），证明修复不是措辞游戏。

边界：§5.1 定理 5.1.2 的 $\alpha_{em}$ 公式未注明 $\langle C\rangle$ 口径，二次依赖差因子 4，本修复**不改动**该经验公式与 $1/137$ 数值宣称，只登记为下游口径依赖待独立复核；`RESIDUE-NORM-02` 虽在内部收口为 `Reconciled`，仍维持 L1、`receiptConfirmed=false`、`eligible_to_promote=false`，不自动升级为外部有效。

## 4. 残余登记（BP/killtest 格式）

| `residue_id` | `claimed_class → correct_class` | `must_fail_sentence` | `verdict` / `level` | `eligible_to_promote` |
|---|---|---|---|---|
| `RESIDUE-NORM-02` | `DERIVATION/Metric` → 带规范化协议的局部连通性度量 | 「在 $w=1$、$\delta=1/(1+d^2)$ 下，未声明口径即可令谱表示与局部求和自动一致」→ 现假（严格因子 2） | `Reconciled(规范化协议已书面声明)` / L1 | `false`：内部三定理已按 NORM-PROTO-03 复算收口（G-B2 5/5）；外部收讫与 §5.1 $\alpha$ 口径复核仍待完成 |
| `RESIDUE-VALUATION-01` | 任意两类误差 → 单一离散赋值/受控 adelic 家族 | 「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ 现假（$1/16<1$） | `Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)` / L1 | `false` := `external_receipt_confirmed`（§1.14 已把崩溃定位为 $q_{\rm eff}=\gamma_{v_b}(G)=0$，仅余外部收讫；混赋值崩溃见证不可删除） |

## 5. 与既有文件的关系

- `UNIFIED_MATH_TOOLKIT.md` §3 第 3 步 / §4：本条目是其「抽象双赋值定价接口」候选的执行结果与定量裁决；
- `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.2：§1.8 增第六字段 `valuation_coherence`；§4.4 增两条残余；
- `interface_deconstruction.py`：既有 3 演练与 9/9 自测不改、回执不变，与本探测器**互不覆盖、互不修改**；
- `degeneracy-phase-study/docs/RESULTS_stability.md`：G-C 固定输入的来源；
- `TOE-SYLVA/framework/03_mathematical_framework.md`：G-B 被解构原文；现已按 NORM-PROTO-03 修订 §1.2 与定理 1.3.2/1.3.3/1.3.4（G-B2 复核通过）。

## 6. 边界

本条目只核验有限实例与代数恒等式，不替代 Lean 证明，不认领 ATG 成果归属；所有残余停留在 L1、`receiptConfirmed=false`、`eligible_to_promote=false`。
