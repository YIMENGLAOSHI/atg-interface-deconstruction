# LOCAL-PROTO-04 与 `RESIDUE-LOCAL-01` 内部收口（D-协议 v2.6）

> 对应 TOE-SYLVA `b138dcea`；同源工件见 `protocol/LOCAL_PROTO_04.md`、`protocol/local_proto_04_probe.py`、`protocol/local_proto_04_results.json`、`protocol/03_mathematical_framework.md`、`protocol/INTERFACE_DECONSTRUCTION_CHECKLIST.md`。

## 1. 协议条款（P4.1–P4.4）

| 条款 | 声明 |
|---|---|
| **P4.1 节点 = 点** | 点集 $S=\{x_v:v\in V\}$；节点 $v$ 全部关联腿归属 $x_v$，边 $(u,v)$ 两端分属异点 $x_u\neq x_v$。因果邻域 $\mathcal N(v)$ 仅为异点集合、非等价关系；层化空间的层内不同节点仍是不同点，不得把整层降格为单点。 |
| **P4.2 收缩/外积律** | 同点经 $\mathrm{GL}(V_{x_v})$ 可收缩 $e_i\otimes e_j\mapsto\delta_{ij}$（秩可达 $d$）；异点仅外积型标量限制 $M_{ij}=a_ib_j$（秩 $\le1$），$d>1$ 时跨点收缩不可能。 |
| **P4.3 一阶/二阶分离** | `NORM-PROTO-03` 的 $C(v)=\delta_1\deg_w(v)$ 是一阶异点权重和，不改变 §1.3 三定理；$\chi_{\rm node}(v)=\binom{\deg(v)}{2}$ 是二阶同点配对容量，$K_n$ 上 $\chi/C=n-2$ 发散属定义差异，不得互推。 |
| **P4.4 局域更新前置** | `MATH_PHYSICS_WORLDVIEW` §3.2 的 $R_{s\to t}$ 须附分组 $\pi:\text{legs}\to S$，复合 $\simeq_\varepsilon$ 以 $\pi$ 三层一致为前提；与 `TWO-ERROR-ADMISSIBILITY` 双误差三元组独立，缺一不得称「局域粗粒化」。 |

## 2. 五项机器复算（`local_proto_04_probe.py`，5/5、9/9 自测）

| 复算 | 结果 |
|---|---|
| **N1** 点集格式合法性 | node-pointed 划分在 P3/P4/C4/K3/K1_3 上 5/5 良定义、每条边两端异点 |
| **N2** `NORM-PROTO-03` 无回归 | 直接复用 `probe_g_b2_normalization_fixed()`，5 图三定理全通过 |
| **N3** 预算唯一化 | P4 下每图仅保留 $\chi_{\rm node}$；$K_n$ 上 $\chi/C=n-2$ 与解析一致 |
| **N4** 负对照 | 被排除的层点读法仍随 root 漂移（$K_{1,3}$: 6 vs 4），排除具实质性 |
| **N5** 边界复核 | 复用 `probe_a_cut_blindness()`：D-A 价格差仍由 −0.877 翻正至 +1.134，`RESIDUE-CUT-01` 仍独立悬置 |

## 3. 残余与边界

`RESIDUE-LOCAL-01`：`Overclaim(GROUPING_UNDERSPECIFIED)` → **`Reconciled(LOCAL-PROTO-04 格式已书面声明)` / L1**，仍维持 `receiptConfirmed=false`、`eligible_to_promote=false`，须外部收讫方可升级。按断点纪律，不因本条内部收口而连带升级 `RESIDUE-CUT-01`、`RESIDUE-ADELIC-01`、`RESIDUE-BALANCE-01` 或 `RESIDUE-ALPHA-03`。

方法论意义：这是与 `NORM-PROTO-03` 收口 `RESIDUE-NORM-02` 同型的第二次「口径/格式修复 → 复算 → 负对照 → 残余收口」闭环。区别在于 `NORM-PROTO-03` 固定的是**数值口径**（$\delta_1=1/2$、Q/W 换算），`LOCAL-PROTO-04` 固定的是更前置的**格式口径**（哪些 leg 属于同一点）。ATG §1.1 在 TOE 中的内嵌方式由此清晰：不是引入数论结论，而是逼出 TOE 自己必须书面声明的格式条款。

## 4. 回执

`core_sha256 = 8ff3ea268c99e4bbc71957498974a8bfdfb7ab8785536864283327f9cebebc3e`；5/5 复算、9/9 自测、篡改 exit=1、逐字节确定性一致；其余五套探测器与空心守卫 0/0 无回归。
