# 接口解构清单：统一理论的数学接口审查协议

> **编号**：framework 方法论条目（与 `CNF_RESTRUCTURING_2026.md`、`MATH_PHYSICS_WORLDVIEW_2026.md` 配套）
> **版本**：v3.5 · **日期**：2026-12-24 · **状态**：ACTIVE（方法协议；非物理理论主张）
> **触发背景**：算术张量几何（ATG）在 TOE 中不是待接入的数论模块，也不是外部审计对象，而是**解构已有数学接口的操作**。
> **v2.0 回流来源**（本账号既有机制，见 §6）：`CDSI/docs/interface_construction.md` 六元组与组合律、`evidence-schema` 断点登记与怀疑证书、`scale-origination-killtest` 无公理否证与升级判据、`seam-audit` 已知答案对照与二阶可证伪、`research-os` C-009/C-011 三元组纪律、`garden-cases` 自我纠错清单。
> **v2.1 增补**：§1.8 `TWO-ERROR-ADMISSIBILITY` 双误差相容层通用条款，配套 `framework/UNIFIED_MATH_TOOLKIT.md`；探测器自测增至 9/9。
> **v2.2 增补**：§1.8 增第六字段 `valuation_coherence`（统一赋值/受控 adelic 家族），配套 `framework/GENERALIZED_TWO_ERROR_INTERFACE.md` 与独立探测器 `generalized_two_error_interface.py`（3/3 演练、8/8 自测）。
> **v2.3 增补**：`RESIDUE-NORM-02` 规范化协议修复收口——`framework/03_mathematical_framework.md` 增 `NORM-PROTO-03`（$\delta_1=1/2$，口径 Q/W 换算 $\tilde L=\delta_1 L$）并修订定理 1.3.2/1.3.3/1.3.4；`generalized_two_error_interface.py` 增 `G-B2` 与 U9–U11，演练 4/4、自测 11/11。
> **v2.4 增补**：`framework/ALPHA_NORMALIZATION_AUDIT.md` 对 `framework/03` §3.2/§5.1 的 $\alpha_{em}$ 公式做口径灵敏度与自由度复核，登记 `RESIDUE-ALPHA-03`（`TARGET_VALUE_BACK_SOLVE`，与 `RESIDUE-BALANCE-01` 同构）；更正 v2.3 注释：口径 Q/W 不改 $\langle C\rangle$，4 倍灵敏度来自衰减核边值 $\delta_1$。
> **v2.5 增补**：`framework/LOCALITY_PARTITION_AUDIT.md` + `framework/locality_partition_probe.py` 将 §2.1/§2.2 第 2 行 `RESIDUE-LOCAL-01` 从文本判据数值化：同点收缩秩 $d$ vs 异点 $\le1$、因果邻域非等价、$K_{1,3}$ 三分组预算 3/0/6（root=0）或 3/0/4（root=1）、$K_n$ 容量比 $=n-2$ 发散；残余升级为 `Overclaim(GROUPING_UNDERSPECIFIED)`。
> **v2.6 增补**：`framework/LOCAL_PROTO_04.md` + `framework/local_proto_04_probe.py` 以「节点 = 点、同点收缩/异点外积、一阶 $C(v)$ 与二阶 $\chi$ 分离」书面声明格式，内部收口 `RESIDUE-LOCAL-01 → Reconciled(LOCAL-PROTO-04 格式已书面声明)`；复算 N1–N5（5/5、9/9 自测），NORM-PROTO-03 无回归且 `RESIDUE-CUT-01` 仍独立悬置。
> **v2.7 增补**：`framework/ATG_AXIOM_CHECK.md` + `framework/atg_axiom_check.py` 执行 `UNIFIED_MATH_TOOLKIT.md` §4 候选，对 TOE $C(v)$ 做 ATG（Strassen）三公理显式检验：A1 积可加 `BREAK`（实测乘性 $H_C(G\otimes H)=\delta_1^{-1}H_C(G)H_C(H)$）、A2 弱替身 `OK`/张量限制 `UNTESTED`、A3 直和 soft-max `BREAK`（超限 $m-W$ 线性发散）⇒ `NOT_ATG_AXIOMATIC`；同时为 `RESIDUE-CUT-01` 构造非二体不变量候选 Ψ-hd（2×2×2 Cayley 超行列式，GL(2)³ 不变，Y=1 vs U=0）与 Ψ-3（任意 d 主子块和，Y=$\binom d2$ vs U=0），明确候选非定价泛函、`RESIDUE-CUT-01` 保持 `Overclaim`/L1 未升档（4/4 探针、12/12 自测）。
> **v2.8 增补**：`framework/ERR_PROTO_05.md` + `framework/two_error_composition_probe.py` 执行 `UNIFIED_MATH_TOOLKIT.md` §4 候选 2，把 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 的单一 $\varepsilon$ 升为链级双参数相容条款：复合预算律 $(b_c,q_c)=(b_k,\min_i q_i)$（命题 2.2）、每步相容 ⇏ 链相容必败见证（链比值 10 vs 每步 0.1）、单调地板充分条件与 $b/q\to0$ 链稳定性（命题 3.3/3.4）；`RESIDUE-ERR-01 → Reconciled(ERR-PROTO-05 条款已书面声明)`，维持 L1/`receiptConfirmed=false`（5/5 探针、18/18 自测）。
> **v2.9 增补**（2026-12-24）：`framework/SPEC_PROTO_06.md` + `framework/spectral_budget_probe.py` 执行 `UNIFIED_MATH_TOOLKIT.md` §4 候选 3（三条候选全部完成）：λ₂ 拼接法则实测为 soft-min（直并谱集定律 λ₂ 断接归零）与 join 精确公式 $\lambda_2(G\vee H)=\min(N,n_2+\lambda_2(G),n_1+\lambda_2(H))$ 超可加（加法是下预算），预算方向为最差割上界（RQ 桥割 + 归一化 Cheeger $\Phi^2/2\le\tilde\lambda_2\le 2\Phi$，$K_8$ 饱和）；barbell 必败见证（组件 4 vs 全局 0.354，壄缩 11.3 倍）；1 次正齐次性实测；`RESIDUE-SPEC-01 → Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)`（5/5 探针、16/16 自测）。
> **交接文件**（2026-12-24，v3.5 同步刷新）：`framework/WORK_STATUS_AND_HANDOVER.md` — 工作情况说明（v2.0→v3.5 全程、十四套探测器与回执哈希、九条残余状态）与后续工作交代（P0 八条待签、ALPHA-03 锁死顺序、治理台账、维护纪律）。
> **P0 外部收讫包**：`framework/EXTERNAL_RECEIPT_PACKAGE.md` + `framework/receipt_requests/REQ-*.md`（ERR-01/LOCAL-01/SPEC-01/NORM-02/CUT-01/ADELIC-01/VALUATION-01/BALANCE-01 八条一页收讫请求，均保持 `external_receipt_confirmed=false`），配套 `external_receipt_probe.py`（5/5 探针、14/14 自测、确定性回执 `c2df413c…953e`）；排除项仅 `RESIDUE-ALPHA-03` 一条，禁止夹带升级。
> **v3.0 增补**（2026-12-24，执行交接 §5 P1）：`framework/CUT_PROTO_07.md` + `framework/cut_pricing_probe.py` 落实 `RESIDUE-CUT-01` 内部三项解锁条件——GL-不变任意 d 三公理向量价格 $W_\mu(T)=(\log_2 r_i)$（A1 精确可加 / A2 限制单调 / A3 soft-max 宽 1）、三点奇异载荷 $\Lambda_3=\deg\gcd(\Delta_T,\partial\Delta_T)$（与 `LOCAL-PROTO-04` 一阶割秩分离）、`ERR-PROTO-05` 双误差显式下界；必败见证 $W_\mu$ 割盲（$d=2..8$）与 $\Lambda_3$ 在 $d=3$ 失效同时入库。`RESIDUE-CUT-01 → Reconciled(CUT-PROTO-07 内部三项已书面声明)`，维持 L1/`receiptConfirmed=false`（5/5 探针、14/14 自测）。
> **v3.1 增补**（2026-12-24，执行交接 §5 P1）：`framework/ADELIC_PROTO_08.md` + `framework/adelic_height_probe.py` 独立构造 TOE 侧全局高度 $h(T)=\log\max(\|N\|_\infty,D)$（$T=N/D$ 既约，仿射 Weil 高度，$h=\sum_v H_v$ 精确），全位置亏损 $\kappa=\sum_v(H_v-\mathbb E P_v)\le 1\cdot h(T)$ 且 $\lambda=1$ 渐近锐（$\kappa/h\to1-1/n$）；标量 $n=1$ 退化为乘积公式 $\kappa=0$；必败见证 Archimedean-only 预算对 $T=(2^{-a},1^{n-1})$ 击穿（$H_\infty=0$，$\kappa=(1-1/n)a\ln2\to\infty$）。`RESIDUE-ADELIC-01 → Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)`，维持 L1/`receiptConfirmed=false`；不自动收口 `RESIDUE-VALUATION-01`（5/5 探针、22/22 自测）。
> **v3.2 增补**（2026-12-24，独立收口 `RESIDUE-VALUATION-01`）：`framework/VALUATION_PROTO_09.md` + `framework/valuation_coherence_probe.py` 定位赋值相容性的精确断点——ATG 下界中的整除阶须为分母位置的有效增益 $q_{\rm eff}=\gamma_{v_b}(G)=\min_{ij}v_{v_b}(G_{ij})$，同赋值时 $=q$、混赋值时 $=0$；统一下界 $B_m$ 对 $m\in\{2,3,5,7\}$ 载体独立且随 $b/q$ 单调（$B_2=7.90970083$），混赋值 $2^{-4}/3^1$ 格最小步长 $1/16<1$、崩溃阈值 $p^{bR}>\ell^{q(s-R)}$；受控 adelic 家族须满足 $S_b\cap S_q\neq\emptyset$ 且 $\delta_*\to0$，与 `ADELIC-PROTO-08` 的 $\kappa\le h$ 正交（同高度 $\log 6$ 两实例增益一正一零）。`RESIDUE-VALUATION-01 → Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)`，维持 L1/`receiptConfirmed=false`，补入 P0 收讫包 `REQ-VALUATION-01.md`（5/5 探针、20/20 自测）。
> **v3.3 增补**（2026-12-24，独立收口 `RESIDUE-BALANCE-01`）：`framework/BALANCE_PROTO_10.md` + `framework/balance_budget_probe.py` 把「巧合概率压到不可能」升级为可机器复核的声明三元组 $(\mathcal C,\pi,m)$ 与 ATG 平衡条件 $\beta(\mu)=\max_i\mu_i\le1/2\iff h_\infty(\mu)\ge1$ bit：有限前瞻枚举命中代价封顶 $\log_2(N/s)$；选择偏倚崩溃律 $\mu_t=s/k+(k-s)/(kN)$ 存在有限 $N$ 当且仅当 $2s<k$ 且 $N\ge\lceil2(k-s)/(k-2s)\rceil$（$k=3,s=2$ 对任意有限 $N$ 击穿平衡，$\beta=203/303$）；前瞻独立三链代价 $3\log_2 101=19.97463445$ bit 对 $k$ 可加，共享目标选择塌缩为 $0$ bit。`framework/101` 五项声明全缺 ⇒ `BREAK`，数值接近度 $0.036$ 不是高度。`RESIDUE-BALANCE-01 → Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)` / L1，`balance_status_on_101=BREAK(平衡条件未满足)`，`eligible_to_promote=false`，补入 P0 收讫包 `REQ-BALANCE-01.md`；不触碰 `RESIDUE-ALPHA-03` 的 $\delta_1$ 硬前置（5/5 探针、27/27 自测）。
> **v3.4 增补**（2026-12-24，固化 `RESIDUE-ALPHA-03` 硬前置、**不收口不升档**）：`framework/ALPHA_PROTO_11.md` + `framework/alpha_derivation_gate_probe.py` 把 §4.5 的四项合取写成机器可判定门禁：$\alpha^{-1}=(16/\pi^3)x^4N/(\delta_1^2m^2)$ 弹性 $(+4,-2,+1,-2)$、精确反解 $x^*=(\pi^3\tau\delta_1^2m^2/(16N))^{1/4}$ 使水平集 3 维（固定 $\delta_1$ 后 2 自由度、18 组网格全命中）；`framework/03` §1.2.1 的 $\delta_1=1/2$ 属衰减核定义惯例而非排除竞争核的第一性导出（$\delta_1:1/2\to1$ 使 $\alpha_{em}\times4$）；诱饵目标 $\tau'=100$ 使反解 $x$ 漂移 $0.92425399$ 倍，前瞻声明须不变。`RESIDUE-ALPHA-03` 维持 `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1、四项合取全假 ⇒ `BREAK`，继续排除在八条 P0 收讫包外（5/5 探针、24/24 自测）。
> **v3.5 增补**（2026-12-24，治理维护，**不新增准入条款**）：同步刷新 `framework/WORK_STATUS_AND_HANDOVER.md` 至 v3.4 实际状态（十四套探测器 214/214、九条残余、P0 八条、排除项仅 `RESIDUE-ALPHA-03`），并新增 `framework/governance_consistency_probe.py` 跨文件复核台账一致性——逐份重算十四份回执 `core_sha256`、汇总自测计数、核对九条残余在 §4 表中的裁决词（8 `Reconciled` + 1 `Overclaim`）、确认 P0 八条全为 `false` 且签名栏未填、核对文档版本头一致与过期计数已清除、核对 CI 覆盖新增 `governance-consistency` job（24 jobs）；不改变任何残余裁决、不翻真任何 `external_receipt_confirmed`（5/5 探针、24/24 自测）。
> **可复跑工件**：`framework/interface_deconstruction.py` → `framework/interface_deconstruction_results.json`（3/3 演练通过、9/9 自测对照通过、确定性 `core_sha256` 回执）；`framework/generalized_two_error_interface.py` → `framework/generalized_two_error_results.json`（4/4 演练、11/11 自测）；`framework/alpha_normalization_audit.py` → `framework/alpha_normalization_results.json`（5/5 体检、8/8 自测）；`framework/locality_partition_probe.py` → `framework/locality_partition_results.json`（3/3 演练、10/10 自测）；`framework/local_proto_04_probe.py` → `framework/local_proto_04_results.json`（5/5 复算、9/9 自测）；`framework/atg_axiom_check.py` → `framework/atg_axiom_check_results.json`（4/4 探针、12/12 自测、确定性 `core_sha256` 回执）；`framework/two_error_composition_probe.py` → `framework/two_error_composition_results.json`（5/5 探针、18/18 自测、确定性 `core_sha256` 回执）；`framework/spectral_budget_probe.py` → `framework/spectral_budget_results.json`（5/5 探针、16/16 自测、确定性 `core_sha256` 回执）；`framework/external_receipt_probe.py` → `framework/external_receipt_results.json`（5/5 探针、14/14 自测、确定性 `core_sha256` 回执）；`framework/cut_pricing_probe.py` → `framework/cut_pricing_results.json`（5/5 探针、14/14 自测、确定性 `core_sha256` 回执）；`framework/adelic_height_probe.py` → `framework/adelic_height_results.json`（5/5 探针、22/22 自测、确定性 `core_sha256` 回执）；`framework/valuation_coherence_probe.py` → `framework/valuation_coherence_results.json`（5/5 探针、20/20 自测、确定性 `core_sha256` 回执）；`framework/balance_budget_probe.py` → `framework/balance_budget_results.json`（5/5 探针、27/27 自测、确定性 `core_sha256` 回执）；`framework/alpha_derivation_gate_probe.py` → `framework/alpha_derivation_gate_results.json`（5/5 探针、24/24 自测、确定性 `core_sha256` 回执）；`framework/governance_consistency_probe.py` → `framework/governance_consistency_results.json`（5/5 探针、24/24 自测、确定性 `core_sha256` 回执）

---

## 1. 协议定义（D-协议 v2.0）

### 1.1 适用边界

| 理论类型 | 进入 TOE 的方式 | 为什么 |
|---|---|---|
| 一般数学理论 | 基础强化 + 接口对接 + 不认领结论 | TOE 与该理论外部分离，存在可定义边界 |
| **统一数学理论** | **接口解构** | 统一理论的宣称对象就是接口本身；无外部立足点可「使用」他者 |

D-协议只作用于 TOE **自身已经在使用**的数学接口，不用于判定外部成果归属，不把 ATG 的定理写成 TOE 的成果。关系标记沿用 `research-os/TOE-MAPPING.md`：`DERIVATION` / `STRUCTURAL_ANALOGY` / `METAPHOR`（**METAPHOR 不得作为立项或推导依据**）。

### 1.2 接口的六元组（对齐 CDSI 定义 1）

任何待审接口写成
$$\mathcal A=(\,S,\,T,\,\varphi,\,I,\,L,\,T_{\rm test}\,)$$
其中：

| 分量 | 必须写出的内容 | 禁止 |
|---|---|---|
| `S` 源结构 | 对象定义、态射、复合与单位（具体范畴或有限描述的具体结构） | 只写「网络」「因果邻域」等名称 |
| `T` 靶结构 | 同上 | 只写「TOE 框架」「CNF」等名称 |
| `φ` 映射 | `Ob(S)→Ob(T)` 与 `Hom(S)→Hom(T)`，验 `φ(id_x)=id_{φ(x)}`、`φ(g∘f)=φ(g)∘φ(f)`；若只到等价，须声明等价关系 | 只给对象级对应而不验函子性 |
| `I` 不变量 | 每个 `κ∈I` **两侧都可计算**，附关系 `R_κ∈{=,≤,≥,∝}` 与容差 `ε_κ` | 只在一侧可算的量进 `I`（应进 `L`） |
| `L` 损失 | `λ=(名称, 理由代码, 影响的不变量)`，理由仅限于 §1.4 五类 | 无书面理由的「损失」 |
| `T_test` 检验 | `(O, θ, N, decision)`，`O` 可执行观测量、`θ` 数值阈值、`N` 样本/尺度、`decision∈{pass,fail,untested}`；`fail` 必须写明降级到哪一档 | 「定性符合」；不接受无阈值的判定 |

**接口成立四条件**（对齐 CDSI 定义 2）：
1. `φ` 满足函子性（严格或按已声明的等价）；
2. 对每个 `κ∈I`，`R_κ(κ_S(x), κ_T(φ(x)))` 在 `ε_κ` 内成立；
3. `L` 中每一项都有 §1.4 的书面理由；
4. `T_test` 已执行且未失败，或明确标注 `untested`。

**四条缺一，接口记为「未建成」**。只满足「有映射、无不变量」的不是接口。

**反例（词面相似不构成接口）**：MERA 约化密度矩阵的 `S_ent(A)=−Trρ_A logρ_A` 与黑洞视界 `S_BH=Area(∂)/4G` 都叫「熵」，但 `φ:|ψ⟩↦(M,g)` 未定义、`I=∅`，故按定义 1 未建成。ATG 的 `SYLVA_TensorNetwork`、`SYLVA_AdelicGeometry` 与 ATG 张量/adelic 内容的同名平行同理。

### 1.3 解构算子（三步）

对 $\mathcal A$ 施行三步解构：

1. **拆假设**：把隐含假设集 $A$（可分解性、分组方式、误差口径、局域—整体闭合律）逐条显化，禁止用「层」「谱」「信息」「熵」「阿代尔」等词填平；
2. **给定量判据**：用 `T_test=(O,θ,N,decision)` 给出使接口失效的可计算量或可判定条件，并写出**必然失败句**（见 §4.1）；
3. **登记残余**：把 `φ` 不保持、`I` 双侧不可算或组合律链断的结构登记为 `RESIDUE-<接口>-<编号>`（BP 格式见 §4.1），作为下一步研究对象，而不是当作已解决问题。

判定动词沿用 `VERIFICATION_PROTOCOL.md` 的四级（排除 / 存活 / 降级 / 悬置），并锚定置信度级别；**「解构」不是否定特殊模型中的对应，而是撤销全称接口宣称**。

### 1.4 损失的五类合法理由

`L` 中每条理由必须落入下列五类之一，否则不得写为损失（而应视为接口未建成）：

| 代码 | 理由 | 含义 |
|---|---|---|
| L1 | 维数不匹配 | `S` 有量纲而 `T` 无量纲（或反之） |
| L2 | 信息丢弃 | `φ` 非单射，多个 `S` 对象映到同一 `T` 对象 |
| L3 | 边界/方案依赖 | 量依赖边界条件或重整化方案，`T` 无对应结构 |
| L4 | 规范冗余 | `S` 的冗余描述在 `T` 无对应等价类 |
| L5 | 靶侧未定义 | `T` 根本没有该量的定义 |

### 1.5 组合律与链断（对齐 CDSI §3）

设 $\mathcal A_1=(S_1,T_1,\varphi_1,I_1,L_1,T_1)$、$\mathcal A_2=(S_2,T_2,\varphi_2,I_2,L_2,T_2)$，且 $T_1=S_2$（或已声明等价）：

- **类型对齐**：`A1.T == A2.S`，否则立即 `BREAK("type")`；
- **链断**：若存在 `λ∈L1` 与 `κ∈I2` 使 `λ∈Pre(κ)`（`κ` 的计算前提需要 `λ`），立即返回 `BREAK(κ, λ)`，**不得用「近似成立」绕过**；
- **不变量传递**：`κ` 可传当且仅当 `κ∈I1∩I2`（同一泛函且定义域对齐）、`κ∉L1`、`κ∉Pre(I2)` 禁用集；容差累加 `ε_comp(κ) ≤ ε1(κ)+ε2(κ)`，关系 `R_κ` 只能保持或减弱（`=` 可降为 `≤`，不可反向）；
- **损失累积**：`L_comp = φ2(L1) ∪ L2 ∪ L_new`，`L_new` 由 `φ2` 在 `im(φ1)` 上的非单射产生（理由代码 L2）；
- **三态裁决**：`BREAK(κ,λ)` 链断 / `UNTESTED(I,L)` 组合未验证 / `OK(I,L)` 且全部 `ε_comp` 在阈值内才算组合接口成立。

### 1.6 冲突检测与禁止并列（对齐 CDSI §4）

同一对 `(S,T)` 上两条接口 `A`、`B`，若存在 `κ∈I_A∩I_B` 而 `R_A(κ)` 与 `R_B(κ)` 在各自容差内不能同时成立，判冲突。处理：

1. 计算可检验性分数 `Q(A)∈{0,1,2,3,4}`：有可执行 `O` / 有数值 `θ` / 有明确 `N` / `T_test` 已实际执行，各 +1；
2. 保留 `Q` 高者；同分取 `ε` 小者；仍同判「未决」，两条都不得写入结论；
3. 记录失效方的字段级理由（`φ` 非函子 / `κ` 靶侧未定义 / `T_test` 不可执行 / 数值超差）。

**禁止做法**：两条都保留、用「不同视角」并列；冲突未决时相关不变量不得进入汇总表。

### 1.7 二阶可证伪与规范化协议三元组

- **已知答案对照**：探测器须附 ≥7 条已知答案自测（含负对照与篡改检测），任一失败即门禁不通过；每次误报/漏报固化为新对照（源自 `seam-audit/docs/THEORY.md` §5）。
- **确定性回执**：`报告 = f(输入字节集, 探测器版本, 判定参数)`；`core_sha256 = sha256(canonical_json(core))`，`core` 不含时间戳/路径/命令行，后者仅入外层信封；改任一参数或结果即报 `TAMPER`。
- **三元组强制**（源自 C-009 / C-011）：凡比较不变量、保持率或容量声明，必须同时报 **（泛函, 规范化协议, 误差模型）**；跨规范化协议比大小无效。ATG 的 soft-max / 直和法则即规范化协议，不是不变量本身的性质。
- **口径边界**（源自 `garden-cases` C3/C5）：文本层观察 ≠ Lean kernel 依赖事实；引述定理原文必须逐字复制，不得凭记忆改写；仪器误差与负对照须显式声明。

### 1.8 双误差相容层通用条款（`TWO-ERROR-ADMISSIBILITY` · v2.1 增补）

源自 `framework/UNIFIED_MATH_TOOLKIT.md` §3 第 3 步与 ATG Theorem 1.1 / 2.1 的抽象化：**取生成机制，不取素数 2 的算术载体**。

凡把某接口从精确层迁移到近似层（含粗粒化 $\simeq_\varepsilon$、数值截断、离散—连续映射），不得只报单一容差 $\varepsilon$；须同时交出以下五字段，否则组合律只能记 `UNTESTED`，单误差条款直接 `BREAK`：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `errors` | 两类**互异**误差载体：分析面（范数/距离）+ 代数面（赋值/理想/同余） | 单一 $\varepsilon$；D-B 实测直和超限 $2\log_2(d+1)-\log_2 d-2\to\infty$ |
| `compatibility_rate` | 两类误差的显式相容速率（ATG 特例为 $b_n/q_n\to0$，一般接口改用 valuation/理想指标） | 只说「两种误差都很小」而无数率 |
| `explicit_bound` | 在两类误差下仍成立的显式下界/误差界（ATG 特例 Theorem 2.1） | 只有渐近存在性，无有限尺度界 |
| `normalization_protocol` | 显式规范化协议（直和用 soft-max 等），与 `functional`、`error_model` 构成 C-009/C-011 三元组 | 跨协议比大小、把 soft-max 误读为不变量本身的性质 |
| `rate_verified` | 相容速率已实际执行验证；仅声明未验证记 `UNTESTED` | 以「近似成立」绕过链断 |
| `valuation_coherence`（v2.2） | 两类代数误差须由**单一离散赋值**或带高度预算的受控 adelic 家族控制 | 混用互不相容赋值：$Z\in2^{-b}\mathbb Z$ 与 $G\in3^q\mathbb Z$ 时最小余子式可低至 $1/16<1$，迹反证失效 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 组合律三态一致；探测器 `interface_deconstruction.py` 的 `two_error_admissibility()` 已把前五字段固化为机器可执行门禁（自测 T8 正例 / T9 单 $\varepsilon$ 反例）；`generalized_two_error_interface.py` 的 `two_error_gate_v22()` 补第六字段门禁（U6 正例 / U7 互不相容赋值反例）。

### 1.9 三公理准入条款（`STRASSEN-THREE-AXIOM-ADMISSIBILITY` · v2.7 增补）

凡把 TOE 的量提升为「ATG 型可加定价泛函」（进 `UNIFIED_MATH_TOOLKIT.md` §1 第 1 件套），须在同一（泛函, 规范化协议, 误差模型）三元组内逐条交出：

| 条款 | 要求 | 反面症状（`C(v)` 实测） |
|---|---|---|
| A1 积可加 | $H(T\otimes S)=H(T)+H(S)$，两侧可算 | $H_C$ 在 Kronecker 积下为乘性 $\delta_1^{-1}H_C(G)H_C(H)$；$K_3\otimes K_3$ 超限 12（`BREAK`） |
| A2 态射不增 | 张量限制/degeneration 下不增且给出下界 | 仅诱导子图/合并的平凡不增；$K_n$ 上 $\chi_{\rm node}/C(v)=n-2$ 发散，限制语义 `UNTESTED`(L5) |
| A3 直和 soft-max | $H(T\oplus S)=\operatorname{soft}_W(H(T),H(S))$ | $H_C$ 普通加法超限 $m-W$ 随 $m$ 线性发散（`BREAK`） |

三条缺任一条即记为 `NOT_ATG_AXIOMATIC`，禁止把该量写成可拼接定价或用来支撑跨层推导；替身语义必须标 `STRUCTURAL_ANALOGY`，且至少含一个小尺度偶然相等负对照（A1 的 $K_2\otimes K_2$、A3 的 $m=1,W=1$）。机器门禁见 `framework/atg_axiom_check.py`。

### 1.10 链级双参数相容条款（`COMPOSITION-STABILITY-ADMISSIBILITY` · v2.8 增补）

源自 `framework/UNIFIED_MATH_TOOLKIT.md` §4 候选 2 与 `framework/ERR_PROTO_05.md`：凡宣称「$k$ 步粗粒化链 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 保持秩下界」，不得只报每步三元组 $(\epsilon_i,b_i,q_i)$；须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `floor_law` | 书面声明复合 $(b_c,q_c)=(b_k,\min_i q_i)$，复合分解按 `ERR_PROTO_05` 命题 2.2 一次性应用 Theorem 2.1 下界 | 用逐步比值 $\max_i(b_i/q_i)$ 外推复合下界 |
| `monotone_floors` | 声明地板单调不增 $q_1\ge\cdots\ge q_k$，或显式报 $\delta_{\rm chain}=b_k/\min_i q_i$ | 中途收紧地板后取深分母（见证：每步 0.1，链 10） |
| `norm_control` | 声明链范数控制常数 $\Gamma$，$\epsilon_c\le\Gamma\sum_i\epsilon_i$ | 无 $\Gamma$ 时分析面预算不成立，记 `UNTESTED` |
| `total_budget` | 报复合一次性下界 $R\ge(1-\epsilon_c^2)r\frac{q_c-c_c}{q_c+b_c}$ | 「逐步不塌缩 ⇒ 链不塌缩」全称宣称（`BREAK`） |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致：`monotone_floors`（或 $\delta_{\rm chain}\le\delta_{\max}$）不成立即 `BREAK`；`norm_control` 缺失记 `UNTESTED`。机器门禁见 `framework/two_error_composition_probe.py` 的 `composition_gate()`。

### 1.11 谱拼接预算条款（`SPECTRAL-BUDGET-ADMISSIBILITY` · v2.9 增补）

源自 `framework/UNIFIED_MATH_TOOLKIT.md` §4 候选 3 与 `framework/SPEC_PROTO_06.md`：凡把谱量（$\lambda_2$、谱三元组、保持率）用于拼接或跨层推导，须交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `functional_triple` | 报（泛函, 规范化协议, 误差模型）三元组 | 跨码本/协议比大小（C-011 排名翻转） |
| `direct_sum_law` | 声明 `soft-min`（直并谱集定律 λ₂ 断接归零；join 精确公式 $\min(N,n_2+\lambda_2(G),n_1+\lambda_2(H))$ 超可加）；宣称 `additive` 上界即 `BREAK` | 「拼接后 λ₂ ≤ 部件之和」当上界（加法实为 join 的下预算） |
| `bottleneck_budget` | 预算方向为上界（割 RQ / 归一化 Cheeger $\tilde\lambda_2\le 2\Phi$）；局部连通性不作全局下界 | 「组件高连通 ⇒ 全局高 λ₂」（barbell 壄缩 11.3 倍见证） |
| `homogeneity` | 声明 1 次齐次与常数校准换算 | 未声明口径直接引用 $\langle C\rangle$ 型谱量 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；机器门禁见 `framework/spectral_budget_probe.py` 的 `spectral_budget_gate()`。

### 1.12 GL-不变任意 d 三公理定价与三点载荷条款（`GL-INVARIANT-CUT-PRICING-ADMISSIBILITY` · v3.0 增补）

源自 `framework/CUT_PROTO_07.md`：凡宣称「多体共享索引的区分信息可由二体切片判据定价」，须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `gl_any_d_pricing` | 声明 $\mathrm{GL}(d)^3$ 不变、任意 $d\ge2$ 可算的定价泛函及三公理逐条裁决（$W_\mu$：A1 精确向量加 / A2 限制单调 / A3 soft-max 宽 1） | 只报 $d=2$ Cayley 超行列式或依赖节点标号的 Ψ-3，却称「任意 d 定价」 |
| `three_body_load` | 按 `LOCAL-PROTO-04` 将一阶割秩 $r_i$ 与三点载荷 $\Lambda_3=\deg\gcd(\Delta_T,\partial\Delta_T)$ 分列声明，并报必败范围（$W_\mu$ 割盲；$\Lambda_3$ 在 $d=3$ 失效） | 把一阶割秩恒 $[d,d,d]$ 当作三点载荷，或把单标量排序当不变量性质 |
| `two_error_bound` | 报双误差三元组 $(\epsilon,b,q)$ 与 `ERR-PROTO-05` 显式下界 $R\ge(1-\epsilon^2)r\frac{q-c}{q+b}$（§1.10 四字段） | 无算术分母 $b/q$ 的稳定性声明即宣称噪声下不塌缩 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；内部三项齐备但外部收讫未确认记 `UNTESTED`，缺任一内部项记 `BREAK`。机器门禁见 `framework/cut_pricing_probe.py` 的 `cut_pricing_gate()`。本条款不认领 ATG 的 $w/P$ 数值结论。

### 1.13 TOE 侧全局高度与局部亏损预算条款（`ADELIC-HEIGHT-BUDGET-ADMISSIBILITY` · v3.1 增补）

源自 `framework/ADELIC_PROTO_08.md`：凡把全位置局部量以「乘积闭合」或「高度预算」形式用于跨层推导，须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `global_height` | 明确定义精确可算的 $h(T)$ 与既约清分母协议（$T=N/D$ ⇒ $h=\log\max(\|N\|_\infty,D)=\sum_v H_v$） | 只报实数侧极大模或含未约分表示（虚高 $\log g$） |
| `deficit_inequality` | 报局部期望 $\mathbb E P_v$、参考 $H_v$、亏损 $\ell_v=H_v-\mathbb E P_v\ge0$ 与显式 $\kappa\le\lambda h(T)$（本条款 $\lambda=1$，渐近锐） | 强行恢复「局部之积 = 全局」等式，或 $\lambda$ 无显式上界 |
| `must_fail_anchor` | 附必败见证：仅用 Archimedean 预算在 $T=(2^{-a},1^{n-1})$ 上击穿（$H_\infty=0$，$\kappa\to\infty$）；标量 $n=1$ 才退化为乘积公式 | 「补齐 p-adic 即恒等闭合」的全称宣称 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；机器门禁见 `framework/adelic_height_probe.py` 的 `adelic_height_gate()`。本条款为 §1.8 `valuation_coherence` 提供「带高度预算的受控 adelic 家族」这一合法载体，但**不自动收口** `RESIDUE-VALUATION-01`，且不引用 `CUT-PROTO-07` / `LOCAL-PROTO-04` 的中间结论。

### 1.14 赋值相容性与有效整除增益条款（`VALUATION-COHERENCE-ADMISSIBILITY` · v3.2 增补）

源自 `framework/VALUATION_PROTO_09.md`：凡把 §1.8 `TWO-ERROR-ADMISSIBILITY` 的代数面迁移到任意赋值载体或受控 adelic 家族，须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `effective_gain` | 声明分母位置 $v_b$ 与整除位置 $v_q$，且下界中的整除阶取 $q_{\rm eff}=\gamma_{v_b}(G)=\min_{ij}v_{v_b}(G_{ij})$（同赋值 $=q$，异赋值 $=0$） | 把 $2^{-b}\mathbb Z$ 与 $3^q\mathbb Z$ 的 $q$ 直接代入统一余子式下界（$1/16<1$） |
| `place_pairing` | 受控 adelic 家族须交 $S_b\cap S_q\neq\emptyset$ 的公共位置 $v_*$ 与 $\delta_*=b_*/q_*\to0$，链级按 `ERR-PROTO-05` 地板律总账 | 仅报标量高度 $h(T)$ 或仅称「两误差都很小」，未声明位置配对 |
| `height_orthogonality` | 声明 $\kappa\le h(T)$ 只封顶亏损、不恢复余子式下界；附同高度一正一零增益对照 | 以 `ADELIC-PROTO-08` 高度闭合替代 `valuation_coherence` |
| `must_fail_anchor` | 附混赋值崩溃见证 $2^{-4}/3^1$（$B_2=0$、步长 $1/16<1$）与整数阈值 $p^{bR}>\ell^{q(s-R)}$ | 宣称「取机制不取载体」即允许任意互不相容赋值混用 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；机器门禁见 `framework/valuation_coherence_probe.py` 的 `valuation_coherence_gate()`。本条款不认领 ATG 的 $w/P$ 数值结论，不触碰 `RESIDUE-ALPHA-03` / `RESIDUE-BALANCE-01`。

### 1.15 巧合概率平衡条件与选择偏倚条款（`COINCIDENCE-BALANCE-ADMISSIBILITY` · v3.3 增补）

源自 `framework/BALANCE_PROTO_10.md`：凡把「多条独立链数值汇合」表述为巧合概率降低或证据增强，须同时交出：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `declaration_triple` | 前瞻声明 $(\mathcal C,\pi,m)$：有限候选链空间、归一化先验、链质量共轭均摊规则；缺项即巧合概率未定义 | `framework/101` 未枚举候选空间、未声明先验与均摊，$p_{\max}=137$ 直接取目标值 |
| `balance_condition` | 汇总线质量 $\mu$ 满足 ATG 平衡条件 $\beta(\mu)=\max_i\mu_i\le\tfrac12\iff h_\infty(\mu)\ge1$ bit；全局预算取全空间高度而非数值接近度 $\Delta$ | 任一直线承载过半质量却以「三数吻合到 $0.036$」宣称低巧合概率 |
| `finite_space_ceiling` | 报出窗口命中代价 $h_t=-\log_2\mu(\mathcal L_t)$ 及其有限上界 $\log_2(N/s)$，禁止「不可能巧合」全称宣称 | 有限枚举下声称巧合概率归零；忽略候选空间基数 |
| `selection_independence` | 声明目标值未参与链选择；$k$ 条链中 $s$ 条反解时按 $\mu_t=s/k+(k-s)/(kN)$ 复核平衡存在性（$2s<k$ 且 $N\ge\lceil2(k-s)/(k-2s)\rceil$） | $k=3,s=2$ 任意有限 $N$ 均有 $\mu_t>1/2$；三链全反解时 $h_t=0$ |
| `must_fail_anchor` | 附选择偏倚崩溃见证与「接近度≠高度」对照，并保留原必败句 | 用「三条链都给出 $137.036$」代替独立联合枚举的乘法律 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；机器门禁见 `framework/balance_budget_probe.py` 的 `balance_gate()`。本条款仅书面声明巧合概率的合法载体与崩溃机制，**不宣称** `framework/101` 三链汇合成立，且**不触碰** `RESIDUE-ALPHA-03` 的 $\delta_1$ 第一性原理导出硬前置。

### 1.16 第一性原理导出准入门槛与反解不可辨识性条款（`FIRST-PRINCIPLES-DERIVATION-ADMISSIBILITY` · v3.4 增补）

源自 `framework/ALPHA_PROTO_11.md`：凡以「多输入公式命中观测目标」作为推导或数值预言力证据，须先通过下列机器可判定门槛：

| 字段 | 要求 | 反面症状 |
|---|---|---|
| `zero_dof_declaration` | 输入向量 $\theta$ 全部分量由不依赖目标 $\tau$ 的理论原语固定；对 $\alpha^{-1}=(16/\pi^3)x^4N/(\delta_1^2m^2)$，水平集 $\Phi^{-1}(\tau)$ 须退化为零维 | 4 未知量 − 1 约束留 3 维水平集，固定 $\delta_1$ 后仍 2 自由度、18 组网格全反解命中 |
| `normalization_derivation` | 归一化常数（如衰减核边值 $\delta_1$）须由排除竞争核的第一性原理导出，不得仅为定义惯例 | `framework/03` §1.2.1 取 $\delta_1=1/2$ 来自 $1/(1+d_G^2)$，未排除 $\delta\equiv1$，而 $\delta_1$ 翻倍使 $\alpha_{em}\times4$ |
| `decoy_target_invariance` | 把目标换为诱饵 $\tau'$，声明的输入 $\theta$ 与输出必须不变；反解指纹为 $x^*(\tau')/x^*(\tau)=(\tau'/\tau)^{1/4}$ | $137.035999084\to100$ 时反解 $x$ 精确漂移 $0.92425399$ 倍 |
| `auxiliary_residuals` | 显式登记同文档其他自由拟合常数与量纲残余（§3.2.2 $C_{norm}^*=4/(\pi^3\tau)$，§3.2.1 在 $d=4$ 的 SI 净长度幂次 $-1$） | 把 §5.1 单独修好即宣称全文推导闭合 |
| `must_fail_anchor` | 保留原必败句与四项合取（$\delta_1$ 第一性导出、$\ell_c/\ell_P$ 与 $N_{nodes}$ 独立测定、不用目标 137 反解、外部收讫） | 以单点数值吻合绕过前置，或借其他 `Reconciled` 残余连带升级 |

裁决动词 `OK / UNTESTED / BREAK` 与 §1.5 三态一致；机器门禁见 `framework/alpha_derivation_gate_probe.py` 的 `alpha_derivation_gate()`。**硬纪律**：本条款只固化门槛与不可辨识性定律，**不收口** `RESIDUE-ALPHA-03`，维持 `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1、四项合取全假 ⇒ `BREAK`，不新增 `REQ-ALPHA-01.md`、P0 收讫包仍为八条。

---

## 2. 六道已有接口的解构清单

### 2.1 摘要（保留 v1.0 锚点）

| # | 接口 $\mathcal A$ | 隐含假设 $A$ | 定量判据 / 解构操作 | 残余登记 | 当前状态 |
|---|---|---|---|---|---|
| 1 | 割 / 二分割判据（`framework/03`、`cnf_countermodels.py` G1–G3） | 多体结构由全部二体切片决定 | ATG §1.1：三角形 $D_{\{x,w,y\}}(d)$ 与三 wire 和 $U$ 割秩同为 $d$，而 $w(Y)=\tfrac32\log_2 d$ 与 $P(U)\le\log_2(d-1)+\tfrac32\log_2 3$ 的差距 $\to\infty$ | `RESIDUE-CUT-01` 不可二分割的共享索引 | **已解构并内部收口**（演练 D-A 3/3 + `CUT-PROTO-07`/§1.12 内部三项已声明，外部收讫待） |
| 2 | 局域性 / 可联合操作（因果邻域、层化切丛、局域更新） | 「点」与「局域」直观自明 | ATG *Simultaneous adelic comparison* §1.1：同点 leg 可收缩 $e_i\otimes e_j\mapsto\delta_{ij}$（秩 $d$），异点只能得 $a_ib_j$（秩 $\le1$）；积分映射不增几何价格 | `RESIDUE-LOCAL-01` 局域性 = 接口划分本身 | **已量化并内部收口**（L-A/B/C → `Overclaim`；`LOCAL-PROTO-04` 固定「节点=点」→ `Reconciled`） |
| 3 | 精确→近似 / 粗粒化 $\simeq_\varepsilon$（`MATH_PHYSICS_WORLDVIEW` §3.2） | 单一实数容差 $\varepsilon$，复合可逐层累加 | ATG 定理 2.1：$Y=Z+G+E$，$Z\in2^{-b}\mathbb Z$、$G\in2^{q}\mathbb Z$、$\|E\|_F\le\epsilon\|Y\|_F$ ⇒ $R\ge(1-\epsilon^2)r\frac{q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{q+b}$；且 §2 证明积分割秩不满足直和 soft-max | `RESIDUE-ERR-01` 误差三元组 $(\epsilon,b,q)$ | **已解构并内部收口**（演练 D-B、D-C；链级条款 `ERR-PROTO-05`） |
| 4 | 局部—整体 / 乘积公式（`framework/81` Freund–Witten、`framework/100` adelic DT） | 全位置乘积恒等闭合，补齐 p-adic 即完备 | ATG 定理 A.1 / 1.3：$\sum_v n_v(\mathbb E P_v-H)\le\lambda h(T)$；标量才退化为乘积公式 | `RESIDUE-ADELIC-01` 全局高度 = 局部亏损预算 | **已解构并内部收口**（`ADELIC-PROTO-08`：`h(T)` 构造 + $\kappa\le h$ + Archimedean-only 必败见证） |
| 5 | 多链汇合 / $\alpha^{-1}\approx137$（`framework/101`） | 三条独立链落在同一数值即降低巧合概率 | ATG *Absolute spectral height* §1.2 平衡条件：质量均摊到共轭并加目标质量后，**任一直线不超过总质量一半** | `RESIDUE-BALANCE-01` 链空间与质量分布未声明 | **判据已书面声明并内部收口**（`BALANCE-PROTO-10`/§1.15；`framework/101` 仍 `BREAK(平衡条件未满足)`、外部收讫待） |
| 6 | 谱不变量（`framework/03` $C(v)$、谱三元组、`degeneracy-phase-study`） | 谱量对归一化、码本、分组不敏感 | ATG §3 要求完备测地 CAT(0)、点位正齐次 1 次、直和 soft-max；我方已实测 $\lambda_2$ 仅在平衡码本下最优 | `RESIDUE-SPEC-01` 谱判别力依赖规范化协议 | **存活（条件已内部落实）**：`SPEC-PROTO-06` 已声明齐次性与直和法则（soft-min/join 公式），外部收讫待 |

### 2.2 六元组字段级回填（R1）

| # | `S` / `T` | `φ` 与函子性 | `I`（双侧可算） | `L`（理由代码） | `T_test=(O,θ,N,decision)` | 接口判定 |
|---|---|---|---|---|---|---|
| 1 | `S`=三点张量及其二分割展平；`T`=几何价格泛函 `w/P` | 割展平→秩映射；二体切片保函子性，但**无法表达三点共享索引** | `κ`=割秩（`R_κ`=`=`, `ε=0`，双侧可算且同为 `d`） | `λ`=几何价格 `w(Y)`（L5：靶侧二分割判据无此泛函）；`RESIDUE-CUT-01` | `O`=割秩向量与 `w(Y)-P(U)`；`θ`=`gap>0` 且随 `d` 发散；`N`=`d∈{2..128}`；`decision=fail` → 降级为「仅割秩判据」 | `BREAK(w(Y), 割秩前提)`（D-A） |
| 2 | `S`=因果邻域/层化切丛；`T`=ATG 点-leg 收缩代数 | `LOCAL-PROTO-04` P4.1 固定「节点=点」后：同点 contraction $I_d$（秩 $d$）↔ 异点外积 $ab^{\mathsf T}$（秩 $\le1$） | `κ`=同点/异点收缩值差 $d-1$ 与唯一预算 $\chi_{\rm node}$（双侧可算） | `λ`=一阶 $C(v)$ 与二阶 $\chi$ 的分离声明（L3：历史方案依赖已由 P4.1 排除；L5 已消除） | `O`=（收缩秩, 唯一分组预算 $\chi_{\rm node}$, $C(v)$）；`θ`=P4.1 划分为良定义、$C(v)$ 与 §1.3 三定理无回归、排除读法不稳定；`N`=P3/P4/C4/K3/K1_3、$K_{3..12}$、`C_{4..8}`；`decision=pass`（限 P4.1 声明口径，N1–N5 5/5） | `Reconciled(LOCAL-PROTO-04 格式已书面声明)`（内部收口，L1 外部待收讫） |
| 3 | `S`=TOE 粗粒化 $R_{s\to t}$；`T`=ATG 双误差算术 $Y=Z+G+E$ | $\simeq_\varepsilon$ ↔ $(\epsilon,b,q)$ 预算；**函子性仅在三元组固定时成立** | `κ`=秩下界与 `b/q`（双侧可算，`ε=0.05`） | `λ`=单一标量 `ε`（L1/L3：丢掉算术分母与同余面） | `O`=定理 2.1 下界；`θ`=`b/q→0` 且实际秩≥下界；`N`=`b∈{0,2,4,8,12,24},q=8`；`decision=pass`（限三元组口径） | 存活（附条件，`RESIDUE-ERR-01` 已内部收口：链级条款 `ERR-PROTO-05`/§1.10，外部收讫待） |
| 4 | `S`=全位置局部量；`T`=全局高度 `h(T)` | 局部亏损→高度预算；仅标量退化为乘积公式 | `κ`=亏损和 vs `λ·h(T)`（`ADELIC-PROTO-08` 已构造 TOE 侧精确可算 $h(T)$，$\lambda=1$ 渐近锐） | `λ`=乘积恒等性（L3：方案依赖；L5：`h(T)` 已定义） | `O`=Σ亏损/高度；`θ`=≤λ；`N`=`adelic_height_probe.py`（5/5 探针、22/22 自测）；`decision=pass`（附条件，外部收讫待） | 存活（条件已内部落实，`RESIDUE-ADELIC-01`：`ADELIC-PROTO-08`/§1.13，外部收讫待） |
| 5 | `S`=三链数值汇合；`T`=ATG 平衡条件质量分布 | `φ` 缺：无链空间枚举、先验与均摊规则 | `κ`=链空间质量占比（ATG 侧可算，TOE 侧未定义） | `λ`=「三链独立」前提（L3：按目标 137 事后选取） | `O`=`p_max` 与均摊占比；`θ`=任一直线≤总质量 1/2；`N`=链空间未给出；`decision=fail` → 降级 L1 | `BREAK(平衡条件, 先验缺失)`（§4） |
| 6 | `S`=图拉普拉斯谱；`T`=谱不变量/码本保持率 | 归一化协议 `φ` 必须与码本方法一并声明 | `κ`=`λ₂`、TRANS 保持率（附规范化协议后双侧可算） | `λ`=「最优不变量」跨码本排序（L3：码本方法依赖） | `O`=（不变量, 码本方法, 种子）三元组；`θ`=`effective_K==K` 且 `net_gain≥0.05`；`N`=1044 图、K=4；`decision=pass`（附条件） | 存活（条件已内部落实，`RESIDUE-SPEC-01`：`SPEC-PROTO-06`/§1.11，外部收讫待） |

---

## 3. 可执行演练结果（D-A / D-B / D-C）

运行 `python framework/interface_deconstruction.py --selftest --json framework/interface_deconstruction_results.json`，**3/3 演练通过、7/7 自测对照通过**，并输出确定性 `core_sha256` 回执；`--verify-receipt` 可独立重算并检出 `TAMPER`。

### D-A：多体割秩盲区
对 $d\in\{2,3,4,8,16,32,64,128\}$，三个非平凡割的展平秩在 $Y$ 与 $U$ 上**全部相等**且等于 $d$；而 ATG 上界给出的价格差 $w(Y)-P(U)_{\max}$ 随 $d$ 由 $-0.877$（$d=2$）翻正并增至 $+1.134$（$d=128$）。
> 结论：任何只检验二分割的判据，对三点共享索引是**系统性假阴性**；这与 `cnf_countermodels.py` G1–G3 的裸图自同构盲区同构。
> 组合律标注：`BREAK(w(Y), 割秩前提)`；`I=割秩`、`L=几何价格(L5)`、`T_test.decision=fail`。

### D-B：复合律失效（精确层，尚无误差）
对线上 $0,1,2$ 的两条 wire 直和，ATG 高斯割积分给出 $2\log_2(d+1)$，而「较大者 + $\Delta(S)$」为 $\log_2 d+2$；超限量从 $d=2$ 的 $0.170$ 增至 $d=64$ 的 $4.045$，无界增长。
> 结论：不能先逐点积分再取 max；必须换成对直和按 soft-max 相加的谱泛函。TOE 的 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 若只配单一 $\varepsilon$，在精确层就已缺少算术校正。
> 组合律标注：`BREAK(soft-max 不变量, 单一 ε 复合)`；`ε_comp` 不可用常数 `ε` 封顶。

### D-C：双误差预算（定理 2.1 数值体检）
固定 $r=8,\ \epsilon=0.05,\ q=8$，只改变分母比特 $b$：

| $b/q$ | 0 | 0.25 | 0.5 | 1.0 | 1.5 | 3.0 |
|---|---|---|---|---|---|---|
| 定理 2.1 秩下界 | 7.910 | 6.328 | 5.273 | 3.955 | 3.164 | 1.977 |

全部下界均被实际秩 $8$ 满足；**同样的范数误差 $\epsilon$ 下，$b/q$ 决定秩下界是否塌缩**。
> 结论：粗粒化误差须写成三元组 $(\epsilon,b,q)$，并附加 $b/q\to0$ 的稳定性条件。这是对 `CNF_RESTRUCTURING` §3.2「误差消失」风险的定量版本，并落实 C-009/C-011 的三元组报告纪律。

---

## 4. 残余登记（R2：接入断点/killtest 格式）

### 4.1 登记字段（对齐 `evidence-schema/docs/11-breakpoint-registry.md` 与 `scale-origination-killtest`）

每条 `RESIDUE-*` 必须给出：

| 字段 | 含义 |
|---|---|
| `residue_id` / `interface` | 残余编号与所属接口 |
| `claim` / `claimed_class → correct_class` | 被审原话主张与经核查应属本体类 |
| `file + ref_lines` | 可复核位置（原文摘录不改写） |
| `free_parameters` | 该「推导」实际依赖的自由参数/未声明对象 |
| `must_fail_sentence` | 若主张成立则必为真、但可被证伪的一句；**写不出即不许进入 Metric 档** |
| `loss_entries` | `λ=(名称, L1–L5 理由代码, 影响的不变量)` |
| `break_tag` | 组合律结果 `BREAK(κ,λ)` / `UNTESTED` / `OK` |
| `verdict` | `Suspended` / `Circular-Pending` / `Overclaim` / `Misplaced` / `Reconciled` |
| `level` | 五级证据量表中的真实落点（**不得越级**；`machine_checked` 永不自动跳 `externally_validated`） |
| `eligible_to_promote` | 可计算解锁判据；为 `false` 时禁止升档 |
| `receiptConfirmed` | 外部收讫人 ≠ 作者；无确认即默认 `suspended` |

三条硬规则沿用 BP 登记：**降档不删除**（取消「第一性/定理/必然」措辞，不删原结论）、**Circular-Pending**（从 A 推出 A 中已含之物）、**去自相关**（复用自身拟合参数不算独立验证）。

### 4.2 `RESIDUE-BALANCE-01` 完整登记卡（对 `framework/101` 三链汇合）

**待审接口**：辛几何 CS 层级 $n_{\rm CS}=137$、NCG η 谱流 $137.036$、Adelic 素数截断 $p_{\max}=137$ 三链汇合，文本称「巧合概率压到不可能」。

**解构步骤**：
1. **拆假设**：「三条独立链」隐含「存在已枚举的候选链空间、各链质量有归一化分布、且三条链不是按目标值 $137$ 事后选取」；
2. **定量判据**：ATG 绝对谱高度要求分布质量满足平衡条件（任一直线承载质量 ≤ 总量一半），且全局比较以高度（而非三条数值的接近）作为总预算；
3. **核对文本**：
   - `framework/101` 未给出链空间枚举、先验权重或共轭均摊规则；
   - $p_{\max}=137$ 与 $n_{\rm CS}=137$ 直接取目标整数值，且文本自承「链 3 的预测：若 p-adic DT 理论成熟，可计算 $c_p$ 与 $\delta_{\mathbb R}$」——分数部分属待拟合，非独立推导；
   - 文本以「APS 指标定理 / Connes 循环上同调 / Bhatt–Scholze 棱镜上同调」证明三链「数学等价」，但这些是关于不同上同调理论存在性的定理，**不蕴含数值同等于 137**；这正是 `CNF_RESTRUCTURING` §2.3 警告的「名词互相推出」结构；
   - `framework/100` 已自标 p-adic 虚拟基本类严格构造尚未完成、定理 81.1 为推测性骨架，`framework/101` 自标 DRAFT 与「不自称数学证明」；
   - 与 research-os 的 C-012 选择偏倚猜想同构：样本级「三条链吻合」不能升格为全空间低巧合概率。

**登记卡**：

| 字段 | 值 |
|---|---|
| `residue_id` | `RESIDUE-BALANCE-01` |
| `claim` | 三条独立链汇合把 $\alpha^{-1}=137$ 的巧合概率压到不可能 |
| `claimed_class → correct_class` | `DERIVATION/Metric` → `Indicator`（数值汇合线索） |
| `file + ref_lines` | `framework/101_fine_structure_constant_derivation.md`（三链汇合与 137 取目标值段）；`framework/100_padic_adelic_to_toe_bridge.md`（推测性骨架自述） |
| `free_parameters` | 候选链空间 $\mathcal C$、先验权重 $\pi$、共轭均摊规则 $m$、$p_{\max}$ 与 $n_{\rm CS}$ 的事后取整数 |
| `must_fail_sentence` | 「不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 $\alpha^{-1}$ 落在 $137\pm0.001$」→ **现假** |
| `loss_entries` | `λ=(三链独立性, L3, 巧合概率)`；`λ=(高度预算 h(T), L5, 平衡条件)` |
| `break_tag` | `BREAK(平衡条件, 先验与质量分布缺失)` |
| `verdict` | `Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)`（含 C-012 选择偏倚；`balance_status_on_101 = BREAK(平衡条件未满足)`） |
| `level` | **L1**（仅作档案完备度与数值汇合线索，不作推导或独立预言） |
| `eligible_to_promote` | `false` := `chain_space_enumerated && prior_weights_declared && mass_equalization_defined && !target_value_used_in_selection && external_receipt_confirmed`；五项全真方可升档（`framework/101` 五项均未满足；判据书面声明不翻真，附 `REQ-BALANCE-01.md`） |
| `receiptConfirmed` | `false`（无外部收讫人） |

**裁决**：**判定载体已书面声明，文本原主张仍降级（L1）**。`BALANCE-PROTO-10`/§1.15 已把五项声明与平衡条件 $\beta\le1/2\iff h_\infty\ge1$ bit、选择偏倚崩溃律 $\mu_t=s/k+(k-s)/(kN)$、有限空间天花板 $\log_2(N/s)$ 写成机器门禁并复核必败见证；但 `framework/101` 五项声明全缺且示意两反解链模型（$k=3,s=2$，$\beta=203/303>1/2$）对任意有限 $N$ 击穿平衡。在上述五项于 `framework/101` 上真正补齐并给出不依赖目标 $137$ 的前瞻预测、再检验平衡条件之前，禁止把「三链汇合降低巧合概率」写入正向证据链，亦不得触碰 `RESIDUE-ALPHA-03`。

### 4.3 其余残余的 BP 字段摘要

| `residue_id` | `claimed_class → correct_class` | `must_fail_sentence` | `verdict` / `level` | `eligible_to_promote` |
|---|---|---|---|---|
| `RESIDUE-CUT-01` | 二分割完备 → 仅割秩判据 + 协议依赖一阶度量 | 「任意三点共享索引的区分信息可由全部二体切片恢复」→ 现假（D-A 割秩恒 `[d,d,d]`；Ψ-hd 1 vs 0、Ψ-3 $\binom d2$ vs 0）；且 $C(v)$ 经 A1/A3 `BREAK` 判 `NOT_ATG_AXIOMATIC` | `Reconciled(CUT-PROTO-07 内部三项已书面声明)` / L1 | `false` := `external_receipt_confirmed`（内部三项已落实：GL-不变任意 d 三公理向量价格 $W_\mu$ + `LOCAL-PROTO-04` 三点载荷 $\Lambda_3$ + `ERR-PROTO-05` 显式下界；必败见证 $W_\mu$ 割盲与 $\Lambda_3$ 在 $d=3$ 失效随探测器入库，不认领 ATG 价格，见 `CUT_PROTO_07.md` §5–6） |
| `RESIDUE-ERR-01` | 单一 `ε` 粗粒化 → 三元组 `(ε,b,q)` + 链级复合条款 | 「固定 `ε` 即可保证逐层粗粒化的秩下界不塌缩」→ 现假（D-C：`b/q=3` 时下界 7.910→1.977；链级见证：每步 0.1、链 10） | `Reconciled(ERR-PROTO-05 条款已书面声明)` / L1 | `false` := `external_receipt_confirmed`（算术稳定性条款已内部书面声明并机器复核，仅余外部收讫） |
| `RESIDUE-LOCAL-01` | 「点」直观自明 → 局域性 = 必须声明的 leg→point 分组格式 | 「不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律」→ 现假（L-A/B/C）；现已由 `LOCAL-PROTO-04` 书面声明格式并复算（N1–N5 5/5） | `Reconciled(LOCAL-PROTO-04 格式已书面声明)` / L1 | `false`：内部前两项已完成，仍须外部收讫；`RESIDUE-ALPHA-03` / `RESIDUE-VALUATION-01` 独立悬置，不得连带升级 |
| `RESIDUE-ADELIC-01` | 全位置乘积闭合 → 高度亏损预算 | 「仅用 Archimedean 高度即可闭合全位置亏损」→ 现假（$H_\infty=0$ vs $\kappa=(1-1/n)a\ln2\to\infty$）；TOE 侧 $h(T)=\log\max(\|N\|_\infty,D)$ 使 $\kappa\le h(T)$ 精确闭合 | `Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)` / L1 | `false` := `external_receipt_confirmed`（构造与必败见证已机器复核，仅余外部收讫；不收口 `RESIDUE-VALUATION-01`） |
| `RESIDUE-SPEC-01` | 谱量归一化无关 → 协议依赖 | 「同一不变量的优劣排序在平衡分位与 kmeans 码本下一致」→ 现假（C-011：λ₂ 0.609 vs TRANS 0.592；kmeans 反超 0.619 vs 0.632） | `Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)` / L1 | `false` := `external_receipt_confirmed`（存活条件已内部落实：三元组 + soft-min/join 法则 + 瓶颈上界 + 齐次性均已机器复核） |

### 4.4 v2.2 新增残余（来源 `GENERALIZED_TWO_ERROR_INTERFACE.md`）

| `residue_id` | `claimed_class → correct_class` | `must_fail_sentence` | `verdict` / `level` | `eligible_to_promote` |
|---|---|---|---|---|
| `RESIDUE-NORM-02` | `DERIVATION/Metric` → 带规范化协议的局部连通性度量 | 「在 $w=1$、$\delta=1/(1+d^2)$ 下，未声明口径即可令谱表示与定义 1.2.1 自动一致」→ 现假（严格因子 2） | `Reconciled(规范化协议已书面声明)` / L1 | `false`：内部三定理已按 `NORM-PROTO-03` 复算收口（G-B2 5/5）；外部收讫与 §5.1 $\alpha$ 口径复核仍待完成 |
| `RESIDUE-VALUATION-01` | 任意两类误差 → 单一离散赋值/受控 adelic 家族 | 「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ 现假（$1/16<1$，$\gamma_2(G)=0$，$B_2=0$） | `Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)` / L1 | `false` := `external_receipt_confirmed`（§1.14 四项已书面声明并机器复核，仅余外部收讫；混赋值崩溃见证不可删除，不宣称恢复下界） |

### 4.5 v2.4 新增残余（来源 `ALPHA_NORMALIZATION_AUDIT.md`）

| `residue_id` | `claimed_class → correct_class` | `must_fail_sentence` | `verdict` / `level` | `eligible_to_promote` |
|---|---|---|---|---|
| `RESIDUE-ALPHA-03` | `DERIVATION/Number` → 含自由归一化与尺度输入的插值恒等式 | 「在 `framework/03` 内部不另引先验、不事后反解 $\ell_{causal}/\ell_P$ 与 $C_{norm}$、不依赖 $\delta_1$ 选值即可前瞻性给出 $\alpha^{-1}=137.035999084\pm0.001$」→ 当前不可证成（2 自由度、$\delta_1$ 因子 4、18 组参数全可反解命中） | `Overclaim(TARGET_VALUE_BACK_SOLVE)` / L1 | `false`：须四项合取（$\delta_1$ 第一性原理导出、$\ell_c/\ell_P$ 与 $N_{nodes}$ 独立测定、不用目标 137 反解、外部收讫）；`ALPHA-PROTO-11`/§1.16 已把四项固化为 `alpha_derivation_gate()`（当前全假 ⇒ `BREAK`，诱饵目标检验可判定反解），**不收口、不进入八条 P0 收讫包** |

---

## 5. 与既有治理文件的关系

- `UNIFIED_MATH_TOOLKIT.md`：三件套定义、三层工具清单与五步生成工艺，并给出 §1.8 的理论依据与实例化候选；
- `GENERALIZED_TWO_ERROR_INTERFACE.md`：§1.8 第六字段 `valuation_coherence` 的载体独立性/不兼容崩溃证明与三道 TOE 实例化裁决，配套独立探测器 `generalized_two_error_interface.py`；v1.1 增 `NORM-PROTO-03` 修复复核（G-B2）；
- `VALUATION_PROTO_09.md`：§1.14 落地原文，以有效整除增益 $\gamma_{v_b}(G)$ 定位载体独立性边界，与 `ADELIC-PROTO-08` 高度预算正交，内部收口 `RESIDUE-VALUATION-01`，配套 `valuation_coherence_probe.py`（5/5 探针、20/20 自测）；
- `BALANCE_PROTO_10.md`：§1.15 落地原文，以 $(\mathcal C,\pi,m)$ 声明三元组、ATG 平衡条件与选择偏倚崩溃律定位「巧合概率」的合法载体，内部收口 `RESIDUE-BALANCE-01` 的判据而维持 `framework/101` 的 `BREAK`，配套 `balance_budget_probe.py`（5/5 探针、27/27 自测）；
- `ALPHA_PROTO_11.md`：§1.16 落地原文，固化 $\delta_1$ 第一性原理导出硬前置、3 维水平集不可辨识律与诱饵目标不变性检验，维持 `RESIDUE-ALPHA-03 = Overclaim`/L1、不收口，配套 `alpha_derivation_gate_probe.py`（5/5 探针、24/24 自测）；
- `governance_consistency_probe.py`：v3.5 治理台账一致性门禁（不新增条款），跨文件复核回执哈希、自测计数、残余裁决词、P0 未伪造、文档版本与 CI 覆盖，配套 `WORK_STATUS_AND_HANDOVER.md`（5/5 探针、24/24 自测）；
- `03_mathematical_framework.md`：`NORM-PROTO-03` 落地原文（§1.2 规范化协议与 §1.3 三定理修订），§5.1 定理 5.1.2 的口径责任归因已更正为衰减核边值 $\delta_1$，数值预言力由 `RESIDUE-ALPHA-03` 登记；
- `ALPHA_NORMALIZATION_AUDIT.md`：§3.2/§5.1 的 $\alpha_{em}$ 灵敏度、自由度与量纲审计，登记 `RESIDUE-ALPHA-03`；
- `LOCALITY_PARTITION_AUDIT.md`：ATG §1.1 点分组律的数值化与 TOE 局域原语裁决，配套 `locality_partition_probe.py`，将 `RESIDUE-LOCAL-01` 由文本判据升级为定量 `Overclaim`；
- `LOCAL_PROTO_04.md`：以 P4.1–P4.4 书面声明「节点=点、同点收缩/异点外积、一阶 $C(v)$ 与二阶 $\chi$ 分离」，内部收口 `RESIDUE-LOCAL-01`，配套 `local_proto_04_probe.py`（N1–N5 5/5）并同步 `MATH_PHYSICS_WORLDVIEW_2026.md` §3.2；
- `ATG_AXIOM_CHECK.md`：§1.9 三公理准入条款的落地检验（A1/A3 `BREAK`、A2 弱 `OK`/强 `UNTESTED`），为 `RESIDUE-CUT-01` 构造 Ψ-hd/Ψ-3 非二体候选并写全 BP 升档条件，配套 `atg_axiom_check.py`（4/4 探针、12/12 自测）；
- `CNF_RESTRUCTURING_2026.md`：D-协议是其「定点问题与基线 → 最弱抽象 → 判别实验」在**数学接口层**的延伸；
- `MATH_PHYSICS_WORLDVIEW_2026.md` 结论 10/12：一般理论走接口联邦，统一理论走接口解构，二者不冲突；
- `VERIFICATION_PROTOCOL.md`：本清单的「降级 / 悬置」判定动词显式锚定 L1–L4；
- `framework/cnf_countermodels.py`：G1–G3、M1、I1、C1 为 D-A 的低阶实例，`interface_deconstruction.py` 为高阶补充，两者互不覆盖、互不修改；
- `evidence-schema/docs/11-breakpoint-registry.md`、`09-synthesis-incompleteness.md`：本清单残余字段、C1/C2/C3 硬约束与「不可自动升级」边界的直接来源；
- `CDSI/docs/interface_construction.md`：六元组、损失五类理由、组合律与冲突检测的形式来源；
- `seam-audit/docs/THEORY.md`：7 已知答案对照与二阶可证伪回执的来源。

---

## 6. 回流来源清单（本账号经验，2026-12-23 盘点）

| 仓库 | 原文路径 | 回流到本协议的机制 |
|---|---|---|
| `CDSI` | `docs/interface_construction.md` | §1.2 六元组与定义 2、§1.4 五类理由、§1.5 组合律、§1.6 `Q(A)` |
| `evidence-schema` | `docs/11-breakpoint-registry.md`、`09-synthesis-incompleteness.md` | §4.1 BP 字段与三条硬规则、禁止自动升级、C1 反 master framework |
| `scale-origination-killtest` | `REPORT.md`、`ScaleKill.lean` | §4.1 `must_fail_sentence` 与 §4.2 `eligible_to_promote` |
| `seam-audit` | `docs/THEORY.md`、`seam_audit/selftest.py` | §1.7 已知答案对照与报告确定性重算 |
| `research-os` | `METHOD.md`、`TOE-MAPPING.md`、`degeneracy-phase-study/RESULTS_stability.md` | §1.1 关系标记、§1.7 三元组纪律与 `net_gain` 零模型 |
| `garden-cases` | `docs/自我纠错案例.md` | §1.7 口径边界（仪器≠语义、引述原文、负对照显式声明） |
