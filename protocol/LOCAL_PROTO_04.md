# LOCAL-PROTO-04：TOE 局域接口的 leg→point 分组格式协议

> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（格式声明；非物理理论主张）
> **收口对象**：`RESIDUE-LOCAL-01`（由 `Overclaim(GROUPING_UNDERSPECIFIED)` 内部收口为 `Reconciled(LOCAL-PROTO-04 格式已书面声明)`，维持 L1、`receiptConfirmed=false`、`eligible_to_promote=false`）
> **落点**：`framework/03_mathematical_framework.md` §1.2（本协议摘要）；`MATH_PHYSICS_WORLDVIEW_2026.md` §3.2（$R_{s\to t}$ 的格式前置）
> **机器复核**：`framework/local_proto_04_probe.py` → `framework/local_proto_04_results.json`（5/5 复算、9/9 自测、`core_sha256 = 8ff3ea268c99e4bbc71957498974a8bfdfb7ab8785536864283327f9cebebc3e`）

## 1. 声明背景

ATG *Simultaneous adelic comparison and arithmetic tensor geometry* §1.1 明确：点集 $S$ 与 leg→point 指派属于 placed tensor 的**格式**；同点两腿可收缩 $e_i\otimes e_j\mapsto\delta_{ij}$（系数矩阵可达秩 $d$），异点两腿限制到标量只能得 $a_ib_j$（秩 $\le1$，维数 $>1$ 时不可能收缩）。

此前 TOE 三处「局域」原语——`framework/03` §1.1.3 因果邻域 $\mathcal N(v)$、`framework/06` §1.1.1 层化空间、`MATH_PHYSICS_WORLDVIEW` §2.2 局域性——均未声明 leg→point 分组。`locality_partition_probe.py` 已量化该欠声明：因果邻域关系在 P3 上非传递（见证 `[0,1,2]`），$K_{1,3}$ 上节点点/边点/层点三读法给出 3/0/6（root=0）或 3/0/4（root=1）三种预算，$K_n$ 上 $\chi_{\rm node}/C(v)=n-2$ 发散。本协议以**最小书面声明**消除该歧义，不改任何已收口的谱口径。

## 2. 协议条款

### P4.1 点集格式（节点 = 点）

对有限无自环因果网络 $G=(V,E,w)$：

1. 点集取 $S=\{x_v : v\in V\}$，即**每个节点 $v$ 是一个 ATG 意义下的点 $x_v$**；边 $(u,v)$ 的两条 leg 分别归属异点 $x_u$ 与 $x_v$（$u\neq v$），节点 $v$ 的全部关联腿归属同一点 $x_v$。
2. 因果邻域 $\mathcal N(v)$ 仅是**异点集合**，不是等价关系、也不表示共点；层化空间 $\mathcal S=(\mathcal S_0,\dots,\mathcal S_n)$ 的各层是光滑流形，层内不同节点仍是不同点 $x_v$，**不得把一整个层降格为单个 ATG 点**。
3. 任何把边中点或层当作点的新格式，必须另立协议并重算所有受影响条款；不得与 P4.1 混用。

### P4.2 收缩 / 外积律

1. **同点**（均属 $x_v$）：允许经 $\mathrm{GL}(V_{x_v})$ 实现内积收缩 $e_i\otimes e_j\mapsto\delta_{ij}$，系数矩阵可达满秩 $d$，收缩律成立。
2. **异点**（分属 $x_u\neq x_v$）：只允许张量积与到标量的外积限制 $f_u(e_i)=a_i,\ f_v(e_j)=b_j$，系数矩阵 $M_{ij}=a_ib_j$ 秩 $\le1$；故当 $d>1$ 时**跨点收缩不可能**。
3. 局域更新映射的合法族由 P4.1 的点集格式唯一决定；未声明点集格式的 $R_{s\to t}$ 不得声称「局域」。

### P4.3 与 NORM-PROTO-03 的接口：一阶量与二阶容量分离

1. `NORM-PROTO-03` 的 $C(v)=\delta_1\deg_w(v)$（$\delta_1=1/2$）是**一阶量**：统计点 $x_v$ 直接关联的异点权重和；P4 不改变 $w,\delta$，故 §1.3 定理 1.3.2/1.3.3/1.3.4 全部保持有效（N2 复核通过）。
2. 同点可收缩腿对数 $\chi_{\rm node}(v)=\binom{\deg(v)}{2}$ 是**二阶配对容量**；在 $K_n$ 上 $\chi_{\rm node}(v)/C(v)=n-2$ 线性发散（N3 复核）。该发散是两种量的定义差异，**不是矛盾**；引用时必须注明所报的是一阶连通性还是二阶容量，不得互推。
3. 在 P4.1 下每图的合法分组预算唯一为 $\chi_{\rm node}=\sum_v\binom{\deg(v)}{2}$；被排除的层点读法仍随 root 漂移（$K_{1,3}$: 6 vs 4，N4 负对照），说明排除是实质性的。

### P4.4 `MATH_PHYSICS_WORLDVIEW` §3.2 局域更新条款

$R_{s\to t}:S_s\to S_t$ 除满足 `TWO-ERROR-ADMISSIBILITY`（D-协议 §1.8，双误差三元组）外，其「局域」必须附点集格式 $S$ 与分组 $\pi:\text{legs}\to S$；点内映射可为 $\mathrm{GL}(V_x)$，跨点映射限外积型秩 $\le1$ 限制（$d>1$ 时不得收缩）。复合 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 的合法性以 $\pi$ 在三层保持一致为前提。

## 3. 复算摘要（N1–N5）

| 复算 | 内容 | 结果 |
|---|---|---|
| **N1** | node-pointed 划分在 P3/P4/C4/K3/K1_3 上良定义、每条边两端异点 | 5/5 通过 |
| **N2** | 复用 `probe_g_b2_normalization_fixed()` 检验 NORM-PROTO-03 三定理 | 5 图全通过，无回归 |
| **N3** | P4 下预算唯一为 $\chi_{\rm node}$；$K_n$ 的 $\chi/C=n-2$ 解析与数值一致 | 通过（一阶/二阶分离声明） |
| **N4** | 负对照：排除的层点读法在 $K_{1,3}$ 上 root=0/1 得 6/4 | 通过（排除具实质性） |
| **N5** | 复用 `probe_a_cut_blindness()` 确认 P4 不收口 `RESIDUE-CUT-01` | D-A 价格差仍由 −0.877 翻正至 +1.134 |

## 4. 边界声明

1. `LOCAL-PROTO-04` 只收口**格式层欠声明**；不认领 ATG 应用结论，不把 ATG 的点集法律升格为 TOE 的物理结论。
2. 不收口 `RESIDUE-CUT-01`（割秩盲区）、`RESIDUE-ADELIC-01`（TOE 缺全局 $h(T)$ 构造）、`RESIDUE-BALANCE-01` / `RESIDUE-ALPHA-03`（须独立外部输入）；N5 明确验证了这一点。
3. 按账号断点纪律，`RESIDUE-LOCAL-01` 虽内部 `Reconciled`，仍维持 **L1、`receiptConfirmed=false`、`eligible_to_promote=false`**，须外部收讫方可升级。

## 5. 与治理文件的关系

- `INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.6：§2.1/§2.2 第 2 行与 §4.3 回填 `Reconciled`；
- `LOCALITY_PARTITION_AUDIT.md`：本协议的定量依据（L-A/B/C）；
- `GENERALIZED_TWO_ERROR_INTERFACE.md` / `NORM-PROTO-03`：前置数值口径，本条补全其点分组格式前置；
- `ALPHA_NORMALIZATION_AUDIT.md`：下游 §5.1 残余不受本条影响。
