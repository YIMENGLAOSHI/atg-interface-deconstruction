# ATG 三公理对 TOE `C(v)` 的显式检验与 `RESIDUE-CUT-01` 非二体候选

> **编号**：framework 方法论条目（D-协议 v2.7；与 `UNIFIED_MATH_TOOLKIT.md` §4 第一步配套）
> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（纯数学内部方法论；非物理主张）
> **归档镜像**：`YIMENGLAOSHI/atg-interface-deconstruction/docs/15-ATG三公理检验与非二体不变量候选.md`
> **可复跑工件**：`framework/atg_axiom_check.py` → `framework/atg_axiom_check_results.json`（4/4 探针、12/12 自测、确定性 `core_sha256` 回执）
> **边界**：本条目以 ATG 的三公理作为**解构操作**检验 TOE 已有接口；不认领 ATG 的定理、不把 ATG 结论写成 TOE 成果，不改变任何现有物理数值宣称。

---

## 1. 总裁决

`UNIFIED_MATH_TOOLKIT.md` §4 列明下一步候选：「$C(v)$ 与 α 型谱量 → 检验 Strassen 三公理，缺哪条补哪条」。本条目执行该检验并给出结论：

| 公理（`UNIFIED_MATH_TOOLKIT.md` §1） | 最小可计算替身 | 实测结果 | 裁决 |
|---|---|---|---|
| **A1 积可加** $H(T\otimes S)=H(T)+H(S)$ | 图 Kronecker 积 + $H_C(G)=\sum_v C(v)$ | $H_C(G\otimes H)=\delta_1^{-1}H_C(G)H_C(H)$ 在 6 对图上精确成立（$\delta_1=1/2\Rightarrow$ 因子 2）；可加性在 $K_3\otimes K_3$ 失败（18 vs 6，超限 12）。$K_2\otimes K_2$ 偶然相等（2 vs 2）作负对照 | **`BREAK`** |
| **A2 态射（张量限制）不增** $T\le S\Rightarrow H(T)\le H(S)$ | 弱替身：诱导子图/节点合并（边权求和、删内部边）；强语义：张量限制/同点收缩 | 弱替身 5/5 单调且亏损 $=2\delta_1\times$ 内部边权（**平凡**，无下界产出）；强语义下 $C(v)$ 不控制收缩容量：$K_n$ 的 $\chi_{\rm node}/C(v)=n-2$ 发散（3→6） | **`OK`（弱替身）/ `UNTESTED`（张量限制语义，L5）** |
| **A3 直和 soft-max** $H(T\oplus S)=\operatorname{soft}_W(H(T),H(S))$ | 图不交并 $G\sqcup H$（$H_C$ 普通加法）vs $\operatorname{soft}_W(a,b)=W\log_2(2^{a/W}+2^{b/W})$ | $H_C(G\sqcup G)=2m$，$\operatorname{soft}_W(m,m,W)=m+W$，超限 $m-W$ 随 $m$ 线性发散（$m=2$ 起 1→15）；$m=1,W=1$ 时为 0（偶然相等负对照） | **`BREAK`** |

**总判**：`NOT_ATG_AXIOMATIC`。在 `NORM-PROTO-03`（$\delta_1=1/2$、口径 Q/W）与 `LOCAL-PROTO-04`（节点=点）已声明的口径下，$C(v)$ **不是 ATG 型可加定价泛函**：它是一阶二体连通性度量，缺「积的对数定价」与「直和 soft-max」两条核心公理，且在张量限制语义下未建成。这不是对 $C(v)$ 的否定，而是撤销「由谱表示即可升为统一 pricing 泛函」的全称宣称，与 `RESIDUE-SPEC-01`（附条件存活、须声明三元组）及 `RESIDUE-CUT-01`（悬置）一致。

**口径痕迹**：A1 闭式中的因子 $\delta_1^{-1}=2$ 与 `RESIDUE-NORM-02` / `RESIDUE-ALPHA-03` 所记录的 $\delta_1$ 灵敏度同源——换规范化协议只能移动常数，不能把乘性改成可加性，也不能把普通加法改成 soft-max。

---

## 2. 检验对象、替身语义与三元组强制

### 2.1 对象定义

`framework/03_mathematical_framework.md` 定义 1.2.1 + `NORM-PROTO-03`：

$$C(v)=\sum_{u\in\mathcal N(v)}w(u,v)\delta(u,v)=\delta_1\deg_w(v),\qquad \delta_1=\tfrac12,\ w(u,v)=1.$$

图级最小加性提升（本报告唯一使用的替身泛函）：

$$H_C(G):=\sum_{v\in V(G)}C(v)=2\delta_1\sum_{(u,v)\in E(G)}w(u,v)\ \xrightarrow{\ \delta_1=1/2,w=1\ }\ |E(G)|.$$

### 2.2 替身语义声明（`STRUCTURAL_ANALOGY`，非 `DERIVATION`）

TOE 的 $C(v)$ 定义在**无向加权图的节点—邻域**上；ATG 三公理定义在**张量及其积/限制/直和**上。二者不存在现成的函子 $\varphi$，故按 D-协议 §1.2，直接把 ATG 公理套到 $C(v)$ 上属于词面相似。本检验先显式给出最小可计算替身：

- 张量积 → 图 Kronecker 积（邻接矩阵 Kronecker 积，代表二体关系的张量积）；
- 态射 → 诱导子图与节点合并（弱替身）；张量限制/同点收缩则援引 `LOCAL-PROTO-04` 的分组格式；
- 直和 → 图不交并；soft-max 采用固定底 2 的 $\operatorname{soft}_W$，并在 $W\in\{0.5,1,2,4\}$ 上做敏感性检验。

**三元组报告**（C-009 / C-011 强制）：
（泛函 $H_C=\sum_v C(v)$，规范化协议 `NORM-PROTO-03` 口径 Q/W + `LOCAL-PROTO-04` 节点=点，误差模型 精确层 $\varepsilon=0$、无双误差载体）。跨规范化协议比较 $H_C$ 无效；本检验全部在同一三元组内完成。

---

## 3. 逐条定量检验

### 3.1 A1：积可加 → `BREAK`

对无自环简单图，Kronecker 积的边数为 $|E(G\otimes H)|=2|E(G)||E(H)|$，因此（任意 $\delta_1$）：

$$H_C(G\otimes H)=\delta_1^{-1}\,H_C(G)\,H_C(H).$$

$\delta_1=1/2$ 时为严格乘性 $2H_C(G)H_C(H)$，而非 ATG 的可加性 $H_C(G)+H_C(H)$。

| 图对 | $\|E(G\otimes H)\|$ | $H_C(G\otimes H)$ | 可加目标 | 超限 |
|---|---:|---:|---:|---:|
| $K_2\otimes K_2$ | 2 | 2 | 2 | **0（偶然相等负对照）** |
| $K_2\otimes K_3$ | 6 | 6 | 4 | +2 |
| $K_3\otimes K_3$ | 18 | 18 | 6 | +12 |
| $P_3\otimes K_2$ | 4 | 4 | 3 | +1 |
| $C_4\otimes K_2$ | 8 | 8 | 5 | +3 |

> 判别要点：$K_2\otimes K_2$ 碰巧满足可加性，若只取该例将得到假阳性；闭式与 $K_3\otimes K_3$ 证明失败是结构性的。根源是 $H_C$ 计数**边数（乘性二次）**，而 ATG 定价 $w(Y)=\sum_\nu\Delta(I_\nu)\log_2 d_\nu$ 计数**共享索引宽度的对数（可加一次）**。

### 3.2 A2：态射不增 → 弱替身 `OK`（平凡）/ 张量限制 `UNTESTED`

- **弱替身**：合并相邻点 $a<b$ 时，边权相加且内部边权 $w_{ab}$ 被删除，故 $H_C$ 亏损恰为 $2\delta_1 w_{ab}\ge0$；诱导子图只删边，同样不增。P3/K3/K4/C4/K1_3 五例全通过且亏损公式精确。但这类「不增」只是**删权守恒**，不产生任何可证下界，也不约束三点共享索引。
- **强语义**：ATG 的态射是张量限制 / degeneration。按 `LOCAL-PROTO-04` P4.2/P4.3，同点可收缩腿对数为 $\chi_{\rm node}(v)=\binom{\deg(v)}{2}$，而 $C(v)$ 只统计异点一阶权重。在 $K_n$ 上

$$\frac{\chi_{\rm node}(v)}{C(v)}=\frac{(n-1)(n-2)/2}{(n-1)/2}=n-2\ \longrightarrow\ \infty .$$

因此 $C(v)$ 不控制限制/收缩容量；TOE 亦未定义 ATG 意义的张量限制态射类（L5）。故 A2 在 ATG 语义下记为 `UNTESTED`，不得借弱替身的平凡单调性声称「已满足三公理」。

### 3.3 A3：直和 soft-max → `BREAK`

对图不交并，$H_C(G\sqcup H)=H_C(G)+H_C(H)$。取两分量 $H_C$ 均为 $m$，$W=1$：

| $m$ | $H_C(G\sqcup H)$ | $\operatorname{soft}_W(m,m)$ | 超限 $m-W$ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 0（偶然相等负对照） |
| 2 | 4 | 3 | 1 |
| 4 | 8 | 5 | 3 |
| 8 | 16 | 9 | 7 |
| 16 | 32 | 17 | 15 |

$\operatorname{soft}_W$ 自身恒满足 $\max\le\operatorname{soft}_W\le\max+W$（$W\in\{0.5,1,2,4\}$ 敏感性全通过），而 $H_C$ 的普通加法超限 $m-W$ 随 $m$ 线性发散。与 D-B（高斯割积分 $2\log_2(d+1)$ 对 $\log_2 d+2$ 超限 $0.170\to4.045$）同构：精确层即需 soft-max 规范化，单一 $\varepsilon$ 复合律无法封顶（`RESIDUE-ERR-01`）。

---

## 4. `RESIDUE-CUT-01` 非二体不变量候选

`RESIDUE-CUT-01` 的升档条件要求「给出非二体可分解的不变量构造且外部收讫」。本条目给出三个分层候选，并明确其边界。

**必败探针**（复用 `interface_deconstruction.py` D-A）：
$Y=D_{\{x,w,y\}}(d)=\sum_{j=0}^{d-1}e_j\otimes e_j\otimes e_j$ 与 $U=\sum_{j=1}^{d-1}(e_0\otimes e_j\otimes e_j+e_j\otimes e_0\otimes e_j+e_j\otimes e_j\otimes e_0)$，在三个 1-leg 割上展平秩**同为 $[d,d,d]$**，故任何只读取二体切片的函数对二者必然取同值。

| 候选 | 定义 | $Y$ 上取值 | $U$ 上取值 | 性质 |
|---|---|---|---|---|
| **Ψ-hd** | 2×2×2 Cayley 超行列式 $\mathrm{Det}(T)$（$d=2$） | 1（GHZ） | 0（W） | **GL(2)³ 不变**；机器验证三条 leg 的 GL(2) 剪切下不变；非二体切片函数 |
| **Ψ-3** | 任意 $d$：$\sum_{i<j}\big\vert \mathrm{Det}(T\big\vert _{\{i,j\}^3})\big\vert $（主 2×2×2 子块和） | $\binom{d}{2}$（$d=2..8$：1,3,6,10,15,21,28） | 0 | 任意 $d$ 精确可算、整数；**依赖 TOE 节点标号**（非 GL 不变） |
| **ATG 价格差** | $w(Y)-P(U)=\tfrac32\log_2 d-\log_2(d-1)-\tfrac32\log_2 3$ | 见 D-A（$d=2$: −0.877；$d=128$: +1.134） | — | GL 不变且随 $d$ 翻正发散；**结论归属 ATG，本框架不认领** |

**关键边界（防止二次越级）**：
1. Ψ-hd / Ψ-3 只坐实「存在割秩相同的两张量可被区分」，即证实 `must_fail_sentence` 为假；它们**不是定价泛函**——既不具张量积可加性，也不满足直和 soft-max，Ψ-3 甚至依赖标号基，且 Ψ-hd 只在 2×2×2 存在。
2. Ψ-hd 与 ATG 价格方向/机制不同：它分离的是「三点纠缠/超行列式非零」，不能替代 ATG 的下界证书。把「找到非二体不变量」等同于「收口 `RESIDUE-CUT-01`」将构成新一轮 `Overclaim`。
3. 因此 `RESIDUE-CUT-01` 保持 `Overclaim` / L1 / `receiptConfirmed=false` / `eligible_to_promote=false`；升档须同时满足 §5 四项解锁条件。

---

## 5. `RESIDUE-CUT-01` 更新登记卡（BP 格式）

| 字段 | 值 |
|---|---|
| `residue_id` | `RESIDUE-CUT-01` |
| `interface` | 割 / 二分割判据 + `framework/03` $C(v)$ 谱定价 |
| `claimed_class → correct_class` | `DERIVATION/Metric` → 仅割秩判据 + 协议依赖的一阶连通性度量；非二体候选已具形但未定价 |
| `file + ref_lines` | `framework/interface_deconstruction.py`（D-A）；`framework/ATG_AXIOM_CHECK.md` §3–4；`framework/atg_axiom_check.py` |
| `must_fail_sentence` | 「任意三点共享索引的区分信息可由全部二体切片恢复」→ **现假**（割秩恒 $[d,d,d]$，Ψ-hd 1 vs 0，Ψ-3 $\binom d2$ vs 0） |
| `free_parameters` | 三体载荷字段（TOE 未声明）、点标号（Ψ-3 依赖）、规范化协议 $\delta_1$、soft-max 宽度 $W$ |
| `axiom_check` | A1 `BREAK` / A2 `OK`（弱）+ `UNTESTED`（张量限制）/ A3 `BREAK` ⇒ $C(v)$ 非 ATG 型定价泛函 |
| `loss_entries` | $\lambda=$(三点载荷, L5, 几何价格)；$\lambda=$(直和法则, L3, soft-max 不变量)；$\lambda=$(张量限制态射类, L5, 收缩容量) |
| `break_tag` | `BREAK(w(Y), 割秩前提) + BREAK(H_C, ATG A1/A3)` |
| `verdict` | `Overclaim`（非二体候选已构造，但尚非可拼接定价泛函） |
| `level` | **L1** |
| `eligible_to_promote` | `false` := `gl_invariant_any_d_pricing_declared && three_body_load_compatible_with_LOCAL_PROTO_04 && two_error_triple_with_explicit_bound && external_receipt_confirmed` |
| `receiptConfirmed` | `false` |

---

## 6. 复跑与回执

```bash
python framework/atg_axiom_check.py --selftest
python framework/atg_axiom_check.py --generated-at "1970-01-01T00:00:00Z" \
  --json framework/atg_axiom_check_results.json
python framework/atg_axiom_check.py --verify-receipt framework/atg_axiom_check_results.json
```

当前回执：`core_sha256 = c6615bef5c44cad2340a02106a3fb74627de6b38f3988036443236a4a91fdc86`，`probes=4/4`、`selftest=12/12`、`overall=NOT_ATG_AXIOMATIC`。12 条已知答案对照含 A1 偶然相等负对照、A3 小尺度偶然相等负对照、超行列式已知答案（GHZ=1、W=0、秩一张量=0）、GL(2) 不变性、割秩全等 vs Ψ-3 分离、残余未升档与回执篡改检出。

---

## 7. 与既有治理文件的关系

- `UNIFIED_MATH_TOOLKIT.md` §1/§4：执行其「三公理 + `$C(v)$` 缺哪条补哪条」候选；补齐结果是**明确缺 A1/A3，A2 仅弱替身成立**；
- `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.7：§1.9 增三公理准入条款，§4.3 `RESIDUE-CUT-01` 登记卡按 §5 更新；
- `03_mathematical_framework.md`：`NORM-PROTO-03` 与 `LOCAL-PROTO-04` 口径不变，本检验不改动任何定理 1.3.2/1.3.3/1.3.4 与 α 公式；
- `interface_deconstruction.py`（D-A/D-B/D-C）与 `local_proto_04_probe.py`（N1–N5）：直接复用其张量构造、割秩计算与容量比，无回归、不修改既有回执；
- `evidence-schema` / `scale-origination-killtest` / `research-os` C-009/C-011：BP 字段、`must_fail_sentence`、`eligible_to_promote` 与三元组强制的回流来源。
