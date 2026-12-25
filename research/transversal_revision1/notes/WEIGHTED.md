# 有限加权禁盒的双向删除引理

本文独立重述 *A strict improvement for the centered saving in rough coverings* 修订 1 附录 A 的引理 4。第 1 至 3 节为原引理及完整证明。第 4 节为本次新增的适用范围检验，尚待独立审查。完全图的两个主证明均不调用本引理。

## 1. 假设与记号

有限位置集 $S$ 中每个位置 $i$ 有有限取值集 $\Omega_i$，正原子测度 $\mu_i$，总质量 $q_i$ 和指标 $a_i>0$。禁盒 $B$ 在非空支撑 $I_B\subseteq S$ 上要求每一坐标落入给定集合 $B_i\subseteq\Omega_i$。盒的列表有限，允许重复。对于 $J\subseteq S$，只检查 $I_B\subseteq J$ 的盒。避开这些盒的赋值的乘积测度记为 $Z(J)$，其归一化概率记为 $P_J$，并置 $Z(\varnothing)=1$。记 $J-i=J\setminus\{i\}$、$J+i=J\cup\{i\}$。

假设 $S$ 为 good，即每个 $J\subseteq S$ 都有 $Z(J)>0$，且对 $i\in J$ 有 $R_i(J)=Z(J)/Z(J-i)\ge a_i$。取非空 $G\subseteq S$，对 $z\in G$ 额外要求 $a_z\ge1$。对每一无序对 $\{z,y\}\subseteq G$ 指定一族仅支撑在该对上的两两不交禁矩形，允许空族。其并记为 $E_{zy}$，反向取转置。记 $\pi_{zy}=\mu_z\otimes\mu_y$，要求 $\pi_{zy}(E_{zy})\le t$，其中 $t>0$。其余禁盒的支撑任意。

对 $z\in G$ 要求
\[
 T_z=\sum_{y\in G-\{z\}}\frac t{a_y}
 +\sum_{\substack{B\text{ 未指定}\\z\in I_B}}\mu_z(B_z)
       \prod_{j\in I_B-\{z\}}\frac{\mu_j(B_j)}{a_j}
 \le q_z-a_z+\varepsilon,\qquad \varepsilon\ge0.
\]
记 $e_z(J)=R_z(J)-a_z+\varepsilon$，$R_z=R_z(S)$，$e_z=e_z(S)$。
对每一有序对 $(z,y)\in G^2$，$z\ne y$，令 $K=S-z-y$，$A_y$ 为 $K$ 上赋值可在 $y$ 处插入的测度，即在 $K+y$ 上满足所有要求的插入值总质量。定义
\[
 g_{zy}(c)=\sum_{B:\,z,y\in I_B}
 {\bf1}_{B_z}(c)\prod_{j\in I_B-\{z\}}\frac{\mu_j(B_j)}{a_j}.
\]
这里包括未指定盒。假设存在常数 $C,b,\kappa\ge0$，使得对每一这样的有序对及每个 $K$ 上事件 $D$，
\[
 \mathbb E_{P_K}[{\bf1}_D A_y]\le C P_K(D)+b+e_y(K+y),
 \qquad \int g_{zy}\,d\mu_z\le\kappa t.
\]
可以取 $C=\max_{y\in G}q_y,\ b=0$。当总质量很大时，更精细的换测度界有助于控制 $C$。

## 2. 结论

下列和均在 $G$ 上取。置
\[
 W=\sum_z\frac t{a_z},\quad E=\sum_z\frac{t e_z}{a_z},\quad
 F=\sum_z\frac{t e_z}{a_z^2},\quad Q=\sum_z\frac{t R_z}{a_z},
 \quad\Delta=\sum_z(t/a_z)^2,\qquad
 H_0=\tfrac12(W^2-\Delta-E)-E .
\]
则有
\[
 \frac{(H_0)_+^2}{(H_0)_++Q}
 \le \left(\frac{\kappa\sqrt t}{2}+b+\varepsilon\right)W^2+CF+E.
 \tag{1}
\]

## 3. 证明

**删除与重叠。** 对 $U\subseteq J\subseteq S$，在 $P_J$ 下同时要求 $X_j\in B_j$ 对 $j\in U$ 成立的概率至多为
\[
 \frac{Z(J\setminus U)}{Z(J)}\prod_{j\in U}\mu_j(B_j)
 \le\prod_{j\in U}\frac{\mu_j(B_j)}{a_j}.
\]
第一步删去与 $U$ 相交的限制，第二步逐个删除并用 good。这控制了每个未指定盒在 $z$ 处的期望阻挡测度。

令 $h_z(c)$ 为在 $P_{S-z}$ 下 $c$ 可插入的概率，$h_z^{-y}(c)$ 为在 $P_K$ 下的同一概率。令 $\rho_{y|z}=h_y^{-z}/R_y(S-z)$ 为 $P_{S-z}$ 的 $y$ 边际相对 $\mu_y$ 的密度，故 $\rho_{y|z}\le1/a_y$。定义
\[
 D_{zy}=t/a_y-\int_{E_{zy}}\rho_{y|z}(c')\,d\pi_{zy}(c,c').
\]
由密度公式可得
\[
 D_{zy}\ge\frac{t-\pi_{zy}(E_{zy})}{a_y},\qquad
 D_{zy}\ge\frac t{a_y}\left(1-\frac{a_y}{R_y(S-z)}\right),\qquad
 \int_{E_{zy}}(1-h_z^{-y})\,d\pi_{zy}\le a_z D_{yz}.
 \tag{2}
\]
最后一式使用反向边际 $\rho_{z|y}$。固定其他位置的赋值，把 $z$ 处每个被激活的禁盒所禁测度求和，减去它们的并的测度，所得非负量记为 $O_z$。指定矩形在每一对上不交，故其各自测度之和可以用关系 $E_{zy}$ 计算。并的期望测度为 $q_z-R_z$。于是
\[
 \sum_{y\ne z}D_{zy}+\mathbb E_{P_{S-z}}O_z
 \le T_z-(q_z-R_z)\le e_z .
 \tag{3}
\]
以下所有双重和在 $G$ 的有序不同位置上取，另有说明的除外。

**定向。** 每条 $(c,c')\in E_{zy}$ 选 $g_{zy}(c)$ 与 $g_{yz}(c')$ 较小的一端为起点，平手按固定全序。写 $L_{z\to y}\dot\cup L_{y\to z}^{\mathsf T}=E_{zy}$。令
\[
 A=\sum_{z\ne y}\frac{t}{a_z a_y}\pi_{zy}(L_{z\to y}),\qquad
 B_*=\sum_{z\ne y}\frac{t}{a_z a_y}
        \int_{L_{z\to y}}(1-h_z(c))\,d\pi_{zy}.
\]
两个方向系数相同，故 $2A$ 恰为把 $L$ 换成 $E_{zy}$ 后的有序和。由 (2) 第一式及 (3) 得 $2A\ge W^2-\Delta-E$。

**恢复。** $P_{S-z}$ 投影到 $K$ 相对 $P_K$ 的密度为 $A_y/R_y(S-z)$。对 $c$ 在 $K$ 上已受阻的事件用换测度假设。对涉及 $y$ 的新阻挡用本节首个删除界与并集界。由 $R_y(S-z)\ge a_y\ge1$ 得
\[
 1-h_z(c)\le g_{zy}(c)+b+\varepsilon+
 \frac C{a_y}(1-h_z^{-y}(c))+1-\frac{a_y}{R_y(S-z)}.
 \tag{4}
\]
首项对每一无序对贡献的积分至多为
\[
 \int_{E_{zy}}\min(g_{zy},g_{yz})\,d\pi_{zy}
 \le \sqrt{t\int g_{zy}\,d\mu_z\int g_{yz}\,d\mu_y}
 \le \kappa t^{3/2}.
\]
用 $\min(u,v)\le\sqrt{uv}$ 后对指示函数和平方根乘积用柯西不等式。无序系数和为 $(W^2-\Delta)/(2t)$。其余三项分别至多贡献 $(b+\varepsilon)W^2$、
$C\sum_y(t/a_y^2)\sum_{z\ne y}D_{yz}\le CF$ 和
$\sum_z(t/a_z)\sum_{y\ne z}D_{zy}\le E$，这里依次用体积界、(2) 末式和中式，再用 (3)。因此 (1) 右端控制 $B_*$。

**截断。** 令
\[
 m_z(c)=\sum_{y\ne z}\frac1{a_y}\int {\bf1}_{L_{z\to y}}(c,c')\,d\mu_y(c'),
 \qquad f_z=\min(m_z,1-h_z).
\]
把 $m_z$ 中的 $1/a_y$ 换成 $\rho_{y|z}$，函数逐点减小，积分损失至多为 $\sum_{y\ne z}D_{zy}$。所得函数不超过全部阻挡次数的条件期望。它超出至少一次阻挡概率的正部积分至多为 $\mathbb E O_z$。故由 (3) 得 $\int(m_z-f_z)d\mu_z\le e_z$。

在不交并上用 $d\nu=(t/a_z)d\mu_z$，简记 $f=f_z,h=h_z$。于是
\[
 A'=\int f\,d\nu\ge A-E\ge H_0,\qquad
 \int h\,d\nu=Q>0,\qquad \int f(1-h)\,d\nu\le B_*.
\]
$H_0$ 中的 $E/2$ 控制缺少的指定矩形质量，另一个 $E$ 控制截断。两次分别给出上界，公式已将两笔损失相加。由 $0\le f\le1-h$ 得 $f/(1-h)\le f+h$，在 $h=1$ 时左边定义为零。柯西不等式给出 $(A')^2\le B_*(A'+Q)$。因 $A'\ge(H_0)_+$ 且 $v^2/(v+Q)$ 在非负轴递增，(1) 成立。

在算术稿取 $a_z\ge1$ 且 $W=O(1)$ 时，$\Delta\le tW=O(t)$，因此可被其渐近误差吸收。

## 4. 正松弛下的直接应用

这里检验“直接缩放至多恢复 $1/4$”这一判断的适用范围。若概率测度都乘以 $K$，指标取 $K\alpha$，给每对的预算取 $t=K^2c/n$，$G=S$ 且 $|S|/n\to1$，那么在 $\varepsilon=0$ 时预算要求 $c\le\alpha(1-\alpha)\le1/4$。引理本身允许 $\varepsilon>0$。

**推论。** 在完全图逐对禁配概率至多 $c/n$ 的问题中，$c=253/1000$、$n\ge10000$ 时，所有子集上每个概率延拓比都至少为 $1/2$。

**证明。** 反设有包含极小的失败集 $J$，取失败位置 $b_0$，置 $S=J-b_0$。真子集有正避让概率，故失败比值分母严格为正。用 $r_i$ 表示原概率测度下 $S$ 内的延拓比，$w_i=1/(2r_i)\le1$。原边际密度至多 $1/r_i$。在失败位置用并集界得
\[
 \tfrac12<\frac{2c}{n}\sum_{i\in S}w_i .
\]
取 $G=S$，原测度乘以 2，所有禁配按单点矩形指定，$q_i=2,\ a_i=1,\ R_i=2r_i$。缩放保持 good。令
\[
 t=4c/n,\qquad \varepsilon=4c-1=0.012,\qquad
 C=2,\quad b=0,\quad\kappa=1 .
\]
总预算为 $(|S|-1)t\le1+\varepsilon$。$A_y\le2$，且 $\int g_{zy}\,d\mu_z=\pi_{zy}(E_{zy})\le t$。故所有假设成立。
由 $t\sum_iw_i>1$，$1/2\le r_i\le1$，有
\[
 1<W=t|S|\le1.012,\qquad 2r_i-1\le2(1-w_i),
 \qquad F=E\le2(W-1)+\varepsilon W\le0.036144.
\]
又 $Q\le W+E\le1.048144$，$\Delta=tW<0.000103$，
$\sqrt t/2<0.0051$。于是
\[
 H_0>\tfrac12(1-0.000103)-1.5(0.036144)>0.445 .
\]
(1) 左端大于 $0.445^2/(0.445+1.048144)>0.132$，右端小于
$(0.0051+0.012)(1.012)^2+3(0.036144)<0.126$，矛盾。

这说明保留正松弛时，直接缩放结合极小失败集已经可以超过 $1/4$。本推论没有给出 $0.26$。例如在同一代入中改取 $c=0.26,\varepsilon=0.04$，则 $1<W\le1.04$、$E=F\ge0.04W$、$Q\ge W$，所以 $H_0\le(1.04)^2/2-0.06=0.4808$。(1) 左端至多 $0.4808^2/1.4808<0.16$，右端至少 $0.16$。这一特定代入无法产生矛盾，其他代入的最优范围仍未确定。
