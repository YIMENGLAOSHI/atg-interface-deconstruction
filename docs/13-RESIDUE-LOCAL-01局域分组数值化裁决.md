# RESIDUE-LOCAL-01 局域分组数值化裁决（D-协议 v2.5）

> 对应 TOE-SYLVA `844a4861`；同源工件见 `protocol/LOCALITY_PARTITION_AUDIT.md`、`protocol/locality_partition_probe.py`、`protocol/locality_partition_results.json`、`protocol/INTERFACE_DECONSTRUCTION_CHECKLIST.md`。

## 1. 为什么是这一条

D-协议 §2.1/§2.2 第 2 行在 v2.0–v2.4 一直停在 `decision=untested`（「文本判据，数值待补」），是六道接口中最后一个尚未机器化的空白：`RESIDUE-LOCAL-01`（「局域性 = 接口划分本身」）此前仅为 `Suspended`。本轮把它压回 ATG *Simultaneous adelic comparison* §1.1 原文与 TOE 三处局域原语，做成可复跑探测器。

## 2. 核心结论

**ATG §1.1 的收缩律是格式层法律**：点集 $S$ 与 leg→point 指派是 placed tensor 格式的一部分；同点可收缩 $e_i\otimes e_j\mapsto\delta_{ij}$（矩阵 $I_d$、秩 $d$），异点仅得 $a_ib_j$（秩 $\le1$、维数 $>1$ 即不可能）。而 TOE 的三处「局域」原语——`framework/03` §1.1.3 因果邻域、`framework/06` §1.1.1 层化空间、`MATH_PHYSICS_WORLDVIEW` §2.2 局域性——**均未声明 leg→point 分组格式**。

| 演练 | 实测 | 裁决 |
|---|---|---|
| **L-A** 收缩秩障碍 | $d\in\{2,3,4,8,16\}$：同点值 $d$ vs 异点 $\le1$，差严格 $d-1$；秩 1 张量负对照差 0 | 定量确认 ATG 法律，无假阳性 |
| **L-B** 局域原语判定 | P3 上因果邻域 $d_G\le1$ 自反对称但**非传递**（见证 `[0,1,2]`），不构成等价关系/划分；$K_{1,3}$ 上节点点/边点/层点三读法预算 **3 / 0 / 6**（root=0）或 **3 / 0 / 4**（root=1），连 root 都未固定 | `BREAK(格式欠声明)` |
| **L-C** 容量发散 | $K_n$ 上可收缩腿对数 $\binom{n-1}{2}$ 与 `NORM-PROTO-03` 的 $C(v)=(n-1)/2$ 之比为 $n-2$（$n=3..12$ 实测 1,2,4,6,10）；2-正则环 $C_n$ 负对照恒为 1 | 度 $\ge3$ 发散，度 $\le2$ 不可见 |

**与 D-A / G1–G3 的深层同构**：分组歧义的触发阈值也是度 $\ge3$，与「二体切片盲区」同一道墙。TOE 早期的低阶示例全部落在二正则安全区，因此从未触发此解构。

## 3. 残余升级与解锁条件

`RESIDUE-LOCAL-01`：`Suspended` → **`Overclaim(GROUPING_UNDERSPECIFIED)` / L1**。

- `must_fail_sentence`（现假）：「不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律」；
- `free_parameters`：点指派（节点/边/层）、层化 root、leg 维数 $d$、节点度数；
- `eligible_to_promote=false`、`receiptConfirmed=false`；
- 解锁三项合取：①明定 leg→point 分组与同点收缩/异点外积律；②给出与 `NORM-PROTO-03` 同级的 `LOCAL-PROTO-04` 并复算受影响局域更新；③外部收讫。

边界：这是对**格式层欠声明**的定量裁决，不否定 TOE 图论或层化几何本身；P3「层点」仅为压力测试读法，并非 `framework/06` 的断言。与 `RESIDUE-NORM-02`（$\delta_1$ 数值口径）分层不冲突：本条固定的是「哪些 leg 属于同一点」的前置格式。

## 4. 回执

3/3 演练、10/10 已知答案自测、`core_sha256 = dcdb2b20258d6c66280208cfce91c202663965ba70ee7c3da305ac98425dd168`，篡改 exit=1、固定时间戳逐字节一致；其余四套探测器与空心守卫 0/0 无回归。
