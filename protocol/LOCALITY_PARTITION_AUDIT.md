# RESIDUE-LOCAL-01 数值化裁决：局域性 = 必须声明的 leg→point 分组格式

> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（纯数学接口解构；非物理理论主张）
> **可复跑工件**：`framework/locality_partition_probe.py` → `framework/locality_partition_results.json`
> **实测**：3/3 演练、10/10 已知答案自测，确定性回执 `core_sha256 = dcdb2b20258d6c66280208cfce91c202663965ba70ee7c3da305ac98425dd168`；篡改 exit=1、逐字节确定性一致。
> **上游**：D-协议 §2.1 第 2 行、§2.2 第 2 行（原 `decision=untested`，「文本判据，数值待补」）、`UNIFIED_MATH_TOOLKIT.md` 三件套之「旧接口必败探针」。

## 1. 原文锚点

**ATG 侧**（`Simultaneous adelic comparison and arithmetic tensor geometry`，Dec 14 2026，§1.1 Definition 1.1 及紧接段落）：

> "The set of points matters. Two legs at one point can be contracted by $e_i\otimes e_j\mapsto\delta_{ij}$. At distinct points a restriction to scalars on these legs has coefficients $a_ib_j$, so it cannot perform the contraction in dimension greater than one."

该句给出的是**格式层法律**，不是启发式：点集 $S$ 与 leg→point 指派是 placed tensor 格式的一部分；同一张量数组换一组点指派，允许的线性映射族随之改变，因而张量泛函 $\Pi$（§1.2 三公理）与收缩预算一并改变。

**TOE 侧**（三处「局域」原语，均未声明 leg→point 分组）：

1. `framework/03_mathematical_framework.md` §1.1.3：因果邻域 $\mathcal N(v)=\{u:(u,v)\in E\ \text{或}\ (v,u)\in E\}$；§1.2 `NORM-PROTO-03` 固定 $\delta(u,v)=1/(1+d_G(u,v)^2)$、$\delta_1=1/2$、$C(v)=\delta_1\deg_w(v)$。
2. `framework/06_stratified_geometry.md` §1.1.1 / §1.2：因果层化空间 $\mathcal S=(\mathcal S_0,\dots,\mathcal S_n;\mathcal T,\mathcal O)$、Whitney 条件与管状邻域；层是光滑流形，不是有限点集。
3. `MATH_PHYSICS_WORLDVIEW_2026.md` §2.2 第 2 条：「局域性和可分离性：部分系统可在控制其他条件后单独研究，才有短规则的可迁移性」。

## 2. 三道数值体检

### L-A 同点 / 异点收缩律的秩障碍

把目标收缩算子取为 $M=I_d$（对应 $T_{ij}=\delta_{ij}$ 的单位基变换）：

| 分组 | 可实现的系数矩阵 | 矩阵秩 | 单位归一化收缩值 |
|---|---|---|---|
| 两 leg 同点 $x$ | 由 $\mathrm{GL}(V_x)$ 合成的任意 $d\times d$ 矩阵，含 $I_d$ | $d$ | $\mathrm{Tr}(I_d)=d$ |
| 两 leg 异点 $x\neq y$ | 仅 $f_x(e_i)=a_i,\ f_y(e_j)=b_j$，故 $M_{ij}=a_ib_j$ | $\le 1$ | $\max_{\lVert a\rVert=\lVert b\rVert=1}a\cdot b=1$ |

$d\in\{2,3,4,8,16\}$ 全测：收缩差严格为 $d-1$，秩障碍在 $d\ge2$ 恒成立；**负对照**取秩 1 张量 $T=uu^{\mathsf T}$，同点与异点收缩值均为 1、差为 0，无假阳性。这把 ATG「维数大于 1 即不能收缩」由文字变成可判定不等式。

### L-B TOE 局域原语能否充当 ATG 的「点」

**（a）因果邻域不是等价关系。** 取 `NORM-PROTO-03` 的无自环图，$u\sim_{\mathcal N}v\iff d_G(u,v)\le1$：自反、对称成立；在 P3（$0-1-2$）上 $(0,1)\in R$、$(1,2)\in R$ 但 $(0,2)\notin R$，**传递性失败**（反例见证 `[0,1,2]`）。ATG 的「点」要求把 leg 分组到同一个因子空间 $V_x$，即给出一个划分；非等价关系不能充当点划分。

**（b）同一图至少三种兼容分组，收缩预算互异。** 以「可收缩的关联腿对数」记预算 $\chi$：

| 点指派读法 | 与 TOE 哪条原语相容 | $K_{1,3}$ (root=0 中心) | $K_{1,3}$ (root=1 叶) |
|---|---|---|---|
| P1 节点点：每个节点 $v$ 的关联腿同点 | `framework/03` §1.1.3 因果邻域以节点为中心 | 3 | 3 |
| P2 边点：每条边的两端异点、边间不共享点 | 同一因果邻域只说明「直接关联」，未说明共点 | 0 | 0 |
| P3 层点：同层节点的关联腿合并为一点（过粗读法） | `framework/06` §1.1.1 层化（按到 root 距离分层） | 6 | 4 |

$P1\neq P2\neq P3$，且 P3 自身还依赖 root 选值（6 vs 4）——**连分组预算都不是图的不变量**。P5 个测试图（P3/P4/C4/K3/K1_3）中，节点点预算 $\sum_v\binom{d_v}{2}$ 与边点预算 $0$ 处处不同，度 $\ge3$ 时层点又给出第三种值。

### L-C 分组容量发散与二体负对照

固定 `NORM-PROTO-03` 的 $\delta_1=1/2$、单位边权，在 $K_n$ 上每节点 $C(v)=\delta_1(n-1)=(n-1)/2$，而节点点分组的可收缩腿对数为 $\binom{n-1}{2}$，故

$$\frac{\chi_{\rm node}(v)}{C(v)} = n-2 \xrightarrow[n\to\infty]{} \infty .$$

$n=3,4,6,8,12$ 实测比值为 $1,2,4,6,10$，严格等于 $n-2$。**负对照**：2-正则环 $C_n$（$n=4,6,8$）上 $\chi/C=1$ 恒定，无假阳性。

关键结构性结论：**度 $\le 2$ 时分组歧义不可见；度 $\ge 3$ 才发散**。这与 D-A（割秩盲区）及 `cnf_countermodels.py` G1–G3（裸图自同构 $S_2/S_3\ne SU(2)/SU(3)$）的阈值完全同构——TOE 的低阶示例全部落在「二体/二正则」安全区，因此从未触发这条解构。

## 3. 裁决与残余升级

`RESIDUE-LOCAL-01` 由 `Suspended`（文本判据）升级为 **`Overclaim(GROUPING_UNDERSPECIFIED)` / L1**：

- `claimed_class → correct_class`：「点」直观自明 → **局域性 = 必须声明的 leg→point 分组格式**。
- `must_fail_sentence`（现假）：「不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律」。
- `free_parameters`：点指派（节点/边/层）、层化 root、leg 维数 $d$、节点度数。
- `break_tag`：`BREAK(同点收缩秩 d vs 异点 ≤1；K1_3 三分组预算 3/0/6 或 3/0/4；K_n 容量比 = n−2)`。
- `receiptConfirmed = false`、`eligible_to_promote = false`；解锁须三项合取：①在 TOE 对应条款明定 leg→point 分组格式与同点收缩/异点外积律；②给出与 `NORM-PROTO-03` 同级的 `LOCAL-PROTO-04` 声明并复算受影响局域更新；③外部收讫。

## 4. 边界声明

1. 本裁决针对**格式层欠声明**，不是对 TOE 图论或层化几何本身的否证；它说明「局域」一词在三份 TOE 文档中各自成立，但都不能单独替代 ATG §1.1 的点集格式。
2. P3「层点」是压力测试读法（把连续层强行当作一个离散点），并非 `framework/06` 的断言；保留它是为了证明即便强行粗化，分组预算仍随 root 漂移，不存在隐含的唯一解。
3. 与 `RESIDUE-NORM-02` 的分层一致：后者收口 $\delta_1$ 数值口径，本条收口「哪些 leg 属于同一点」的格式口径；两者互不替代。与 `RESIDUE-CUT-01` 同属「二体切片盲区」家族，但本条的作用是**点划分先行于收缩律**，而非割秩不足。

## 5. 与既有治理文件的关系

- `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.5：§2.1 第 2 行、§2.2 第 2 行从 `untested` 回填为数值判定，§4.3 `RESIDUE-LOCAL-01` 升级；
- `UNIFIED_MATH_TOOLKIT.md`：第 2 步「用必败探针逼出泛函」在格式层的实例（探针对 = 同点 $I_d$ vs 异点 $ab^{\mathsf T}$）；
- `framework/03_mathematical_framework.md`：`NORM-PROTO-03` 固定了 $\delta_1$，但固定 $\delta_1$ 不等于固定点分组，本条补全其前置格式；
- `CNF_RESTRUCTURING_2026.md`：§3.2 局域更新 $R_{s\to t}$ 的双参数化（§1.8 `TWO-ERROR-ADMISSIBILITY`）之外，还须声明点分组，否则「局域更新」的合法映射族未定义。
