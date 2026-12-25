# RESIDUE-NORM-02 收口：NORM-PROTO-03 与三定理复算

> 日期：2026-12-23 · 对应 TOE-SYLVA `af84cefc → 95fdb529` · 协议版本 D-2.3

## 1. 前情与一处自我更正

`docs/10` 记录 G-B：`framework/03` 定义 1.2.1 在 $w=1$、$\delta(u,v)=1/(1+d_G(u,v)^2)$ 下给出 $C(v)=\deg(v)/2$，而谱表示 1.3.4 给出 $\sum_{k\ge2}\lambda_k\phi_k(v)^2=\deg(v)$，定理 1.3.2 的 $\sum_v C(v)=\mathrm{Tr}(D)$ 同理失败——严格差因子 2，登记 `RESIDUE-NORM-02` / `BREAK(规范化协议)`。

这里必须更正前一轮的一句草率表述：**单取 $w(u,v)=2$ 不能消除因子 2**。它同时放大定义 1.2.1 的求和项与 $A_{ij}=w(i,j)$ 的谱侧，比值仍为 $1/\delta_1=2$。因子 2 的唯一来源是邻域衰减核在边上的取值 $\delta_1=1/(1+1^2)=1/2$。修复只能显式声明 $\delta$ 与拉普拉斯口径，或改变 $\delta$ 的边值。

## 2. NORM-PROTO-03（已写入 `framework/03` §1.2）

1. $G$ 有限无自环，边权 $w(u,v)=w(v,u)\ge0$；邻域 $\mathcal N(v)$ 仅含 $d_G(u,v)=1$。
2. 保留物理动机下的衰减核 $\delta(u,v)=1/(1+d_G(u,v)^2)$；由无自环 $d_G\ge1$，邻域上恒有 $\delta\equiv\delta_1=1/2$，故 $C(v)=\delta_1\deg_w(v)$。
3. **口径 Q（电荷加权）**：$\tilde A_{ij}=w(i,j)\delta(i,j)$，$\tilde D_{ii}=C(v)$，$\tilde L=\tilde D-\tilde A$，谱记 $\tilde\lambda_k,\tilde\phi_k$。
4. **口径 W（纯权重，定义 1.3.1 原口径）**：$A_{ij}=w(i,j)$，$D_{ii}=\deg_w(v)$，$L=D-A$，谱记 $\lambda_k,\phi_k$。
5. **换算**：$\delta$ 在全部边为常数 $\delta_1$，故 $\tilde L=\delta_1 L$、$\tilde\lambda_k=\delta_1\lambda_k$、$\tilde\phi_k=\phi_k$。

## 3. 三定理复算（已修订 `framework/03` §1.3）

| 定理 | 口径 Q | 口径 W |
|---|---|---|
| 1.3.2 | $\langle C\rangle=\frac1n\mathrm{Tr}(\tilde D)=\frac1n\sum_i\tilde\lambda_i$ | $\langle C\rangle=\frac{\delta_1}{n}\mathrm{Tr}(D)=\frac{\delta_1}{n}\sum_i\lambda_i$（$w\equiv1$ 时 $=\vert E\vert /n$） |
| 1.3.3 | $\tilde\lambda_2\le\frac{n}{n-1}\min_v C(v)$ | $\lambda_2\le\frac{2n}{n-1}\min_v C(v)$ |
| 1.3.4 | $C(v)=\sum_{k\ge2}\tilde\lambda_k\lvert\tilde\phi_k(v)\rvert^2$ | $C(v)=\delta_1\sum_{k\ge2}\lambda_k\lvert\phi_k(v)\rvert^2$ |

定理 1.3.3 的原证明「取 $x$ 为仅在最小连通性节点处有分量的向量」无效（该向量与常向量不正交）；已替换为 $x_{v_*}=-(n-1)$、其余 $x_j=1$，由 $x^\top Lx=n^2\deg_w(v_*)$、$x^\top x=n(n-1)$ 得 Rayleigh 商上界。

## 4. G-B2 机器复核

`protocol/generalized_two_error_interface.py` 新增 `probe_g_b2_normalization_fixed()`：P3 / K3 / C4 / K1_3 / K3_weighted（非均匀边权 1,2,3）五图，Jacobi 谱分解下三定理口径 Q/W 全成立，谱误差与口径误差均 $<10^{-8}$；并以「未口径化的旧 Fiedler 不等式 $\lambda_2\le\frac{n}{n-1}\min C$ 必失败」作负对照（5/5 失败），证明修复不是措辞游戏。

自测从 8/8 增至 **11/11**（新增 U9 三定理、U10 负对照、U11 非均匀加权换算），演练 3/3 → **4/4**；确定性回执 `core_sha256 = 7c6749f1a3ef9043971e87d30b838bc5a9e25006df907f10cb29d8804bde9b3a`，篡改 exit=1。既有 `interface_deconstruction.py`（9/9）、`cnf_countermodels.py`、`hollow_guard.py`（0/0）无回归。

## 5. 诚实边界

- `RESIDUE-NORM-02` 内部收口为 `Reconciled(规范化协议已书面声明)`，仍维持 **L1 / `receiptConfirmed=false` / `eligible_to_promote=false`**——按账号 `evidence-schema` 纪律，内部修复不得自动升级为外部有效。
- `framework/03` §5.1 定理 5.1.2 的 $\alpha_{em}$ 公式未注明 $\langle C\rangle$ 口径；二次依赖使口径切换带来因子 4。本修复**不改动**该经验公式与 $1/137$ 数值宣称，仅登记为下游口径依赖项，待独立复核。
- `RESIDUE-VALUATION-01`（$2^{-b}$ 与 $3^q$ 混用）不受本修复影响，仍为 `BREAK(valuation_coherence)` / L1。
