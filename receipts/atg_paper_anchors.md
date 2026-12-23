# ATG 原文锚点核对表

四个 PDF 取自 `https://github.com/openai/math/tree/main/preprints/`，本地缓存于 `.workbuddy/tmp_atg/`。本表记录裁决所依据的确切页码与陈述，供独立复核。

## 1. `Arithmetic-tensor-geometry-December-11-2026/paper.pdf`（104 页）

| 位置 | 陈述（要点） | 用于 |
|---|---|---|
| Abstract / p1 | 平面点配置；共享索引价格 = 凸包半周长 × $\log_2 d$；$Y^{\otimes n}$ 由 $2^{o(n)}$ 个 wire 积的限制逼近；两类误差（相对欧氏范数趋零 + 被 $2^q$ 整除）；三角形需 $\ge 3n/2-o(n)$ wire 容量 | 三件套定义、判据①② |
| p1 §1.1 | $x,y$ 单位距离共享 1 bit 价格 1；三点等边三角形价格 $3/2$，每多复制一份增 $1/2$；「One step in building the theory with AI was to extend a lower bound for exact tensor networks to the simultaneous approximations that arise in taking a field trace」 | AI 参与方式与技术瓶颈驱动外溢 |
| p2 | $w(Y)=\sum_\nu\Delta(I_\nu)\log d_\nu$；$Y\propto$ 积可加、张量限制不增、直和用不交块；$Y^{\otimes n}=Z_n+G_n+L_n$ 精确条件 | 三公理、判据① |
| p2–3 Theorem 1.1 | 存在相容普通谱泛函 $H$，$H(D_I(d))=\Delta(I)\log d$；$\Delta(S)>0$ 时 $H=\Delta(S)\log\phi_S$；估计 (1.1)：$(1-\alpha-\beta)(P(Y)-P(Z))\le(\alpha+\beta)\mathrm{diam}(S)\log D_Y+\Delta(S)\log 3$，$\alpha=\log(1+3\|L\|_F/\|Y\|_F)$，$\beta=b/(b+q)$ | 判据②④（显式但非构造） |
| p3 Corollary 1.2 | $b_n/q_n\to0$、$\|L_n\|_F/\|Y\|_F^n\to0$ ⟹ $\liminf P(Z_n)/n\ge w(Y)$；$2^{o(n)}$ 项逼近器最大 wire 长度 $\ge nw(Y)-o(n)$ | 判据①及其逼近器限定 |
| p3 割秩盲区 | $Y=D_{\{x,w,y\}}(d)$ 与 little CW $U=\sum_{j=2}^d(e_1\otimes e_j\otimes e_j+e_j\otimes e_1\otimes e_j+e_j\otimes e_j\otimes e_1)$ 割秩同为 $d$；$P(U)\le\log_2(d-1)+\tfrac32\log_2 3$ 而 $w(Y)=\tfrac32\log_2 d$，gap 随 $d\to\infty$ | 必败探针、`RESIDUE-CUT-01` |
| p6 Theorem 2.1 | $Y=Z+G+E$，$Z\in2^{-b}\mathbb Z$，$G\in2^q\mathbb Z$，$\|E\|_F\le\epsilon\|Y\|_F$ ⟹ $R\ge(1-\epsilon^2)r\frac{q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{q+b}$ | 判据②、D-C 演练 |
| p7 cut integral | $\Delta(I)=\sqrt{2\pi}\,\mathbb E\max_{x\in I}g\cdot x$；$\log$ flattening rank 对高斯阈值积分 $=w(Y)$；直和 $2\log_2(d+1)>\log_2 d+2$（$0,1,2$ 共线两 wire），超限无界 | 凸几何来源、D-B 演练 |
| p8 Proposition 3.1 | 谱点空间紧；逐点严格小于 ⟹ 固定 $C$ 使 $X^n\le CY^n$；域扩张保持联合求值 | 非构造性来源 |
| p4 §1.3 Theorem 16.4 / 16.7 | 多项式证书、$\rho Q\ge H/g^4$、所有共轭的 $w(Y)+1$ 界、高度界与增长条件 | 判据③应用层限定 |

## 2. `Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf`（218 页）

| 位置 | 陈述（要点） | 用于 |
|---|---|---|
| Abstract / p1 | 对每个 $\lambda>0$ 构造各位置 $v$ 的局部测量分布；$\sum_v n_v(\mathbb E P_v-H)\le\lambda h(T)$；Hodge 过滤在固定非主超滤子的同一极限下对齐 | 判据④、非构造性限定 |
| Introduction p1 | $\mathrm{diag}(1,p)$ 在 $\mathbb Q$ 上秩 2、模 $p$ 秩 1；乘积公式中 $-m\log p$ 与 $m\log p$ 抵消；问「多于两个指标或矩形矩阵时什么叫行列式」 | ATG 的问题起源 |

## 3. `Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf`（207 页）

| 位置 | 陈述（要点） | 用于 |
|---|---|---|
| Abstract / p1 Theorem 1.1 | 在 **balance condition** 下用绝对高度与显式二次型；非有理点通过调整目标高度移除条件；$\sum_v n_v b_2(c_v,d_v)<2h_2(x)-0.8588$ 等显式常数 | 平衡条件与方法论对照 |

## 4. `Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf`（162 页）

与 ATG + Adelic 双线合并相关；用于确认 12 月 11–14 日发展脉络（张量欧氏几何 → ATG → adelic 比较 → 谱高度 → Beal / BSD 应用）的连续性。
