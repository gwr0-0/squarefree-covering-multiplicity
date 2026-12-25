# 小预算下的二阶极值及近最优结构

研究稿 [proved]。未独立评审，未查新。沿用 CONSTRUCTION.md 的 $F_n(c)$ 和 PROOF.md 的条件分布、$L_i,B_i$ 与两种平均。本证明不依赖前几轮存在性常数或计算证书。

## 1. 结论

**定理 3.** 在 $c\downarrow0,\ nc\to\infty$ 的任意联合极限下，
$$
 \boxed{\quad \log F_n(c)=-c/2-3c^2/8+o(c^2).\quad} \tag{1}
$$
更定量地，右侧的误差是 $O(c^3+c/n+c\sqrt{c/n})$。因此先固定 $c$ 取 $n\to\infty$ 的上极限或下极限，再让 $c\downarrow0$ 时，两个包络的对数都是 $-c/2-3c^2/8+O(c^3)$。未证明固定正 $c$ 时两个包络相等。

**定理 4.** 在同一联合极限中，考虑满足 $p_{ij}\le c/n$ 且 $n^{-1}\log Z=-c/2-3c^2/8+o(c^2)$ 的系统。给每个禁配点 $(x,y)\in E_{ij}$ 定向，从局部度 $d_{ij}(x)$ 与 $d_{ji}(y)$ 较小的一端指向另一端，平局任选。此处的方向从阻挡质量小的端出发，和构造中标签所指的方向可相反。则下述结论成立。

1. 实际使用的平均质量 $b=n^{-1}\sum_{i<j}p_{ij}$ 满足 $c(1-1/n)-2b=o(c^2)$。
2. 令 $D_i^+(x)$、$D_i^-(x)$ 为出、入方向的局部度总和。则 $\overline{|D^+-c/2|}=o(c)$。存在各部内的集合 $A_i$，其平均质量为 $o(1)$，使得 $\overline{\mathbf1_{A^c}D^-}=o(c)$。
3. 可以删去平均质量 $o(c)$ 的禁配，使所有剩余边都从 $A_i$ 外的值指向相应 $A_j$ 内的值，并且每个收边值只从一个部收边。删除后第 2 项的出度结论仍成立。

这里的平均始终先按部内原始概率积分，再按部作算术平均。删边质量按无序对求和除以 $n$。结论不要求入边覆盖其来源部的所有普通值，也不唯一确定最优构造。

## 2. 激活与精确总损失

以下取 $0<c\le1/8$。令每部独立以概率 $s\in(0,1]$ 取原值，否则取无禁配的空值。记 $Z_s$ 为避让概率，$z_i,z_{ij}$ 等均针对激活后系统，$q=cs^2$，每对预算 $q/n$。令
$$
 A(q)=2/(1+\sqrt{1-4q}),\qquad a=1/A(q),\qquad a=1-q/a.
$$
所有非空子系统的每个恢复比均至少为 $a$。归纳使用插入失败的并集界，每一项不超过 $(q/n)/a$，从单点即可开始。故 $a\le w_i=nz_i/\sum_jz_j\le1/a$，其中 $z_i/Z_s\in[1,1/a]$。在以下带横线或尖括号的式子里，部内均对激活后的测度积分，除非明确写原始测度。

记 $t_i=P_{S-i}(N_i\ge1)$，$O_i=E_{S-i}N_i-t_i$，$Y=\langle L+O\rangle$，$R=\sum_i z_i/(n Z_s)$，$\Delta=c(1-1/n)-2b\ge0$。命中次数公式给出
$$
 1-1/R=\langle t\rangle
 =\frac1n\sum_i w_i\sum_{j\ne i}\frac{s^2p_{ij}}{r_{j|i}}-Y
 \le q A(q)-a s^2\Delta-Y. \tag{2}
$$
这是先对每对补到预算求上界，再扣除不足的部分，利用 $w_i/r_{j|i}\ge a$。由 $u\mapsto1/(1-u)$ 在 $[0,1)$ 上导数至少 1 且 $1/(1-q A(q))=A(q)$，
$$
 R\le A(q)-a s^2\Delta-Y.
$$
每部激活概率分开时 $Z_s$ 逐变量仿射，置零等价于删除该部。链式法则给 $s Z_s'=n Z_s-\sum_i z_i$，故
$$
 -\frac1n\log Z =\int_0^1 (R-1)\frac{ds}{s}.
 \tag{3}
$$
在零点 $Z_0=1$，且 $1\le R\le A(q)=1+O(s^2)$，所以积分收敛。

## 3. 双向计数给出出端系数 $3/2$ 与入端系数 $1/2$

对一个禁配点，在 $P_{S-i-j}$ 下设两个端点被旧赋值阻挡的事件分别为 $C_i,C_j$，概率 $U_{ij}(x),U_{ji}(y)$，记为 $U,V$。将 $B_i$ 的和按定向分成 $B_i^+$、$B_i^-$，即把 $d_{ij}(x)$ 换成相应方向的激活后局部度。两向在加权平均中共享权重 $nz_{ij}/\sum_i z_i$。在每个点上 $\langle L\rangle=\langle B\rangle$ 的两向系数合计 $U+V$。又因
$$
 (N-1)_+\ge N\mathbf1_{N\ge2}/2,
$$
$\langle O\rangle$ 至少提供附加系数
$(P(C_i\setminus C_j)+P(C_j\setminus C_i))/2$。确实，$j$ 阻挡且还有其他部阻挡 $x$，正需要 $y$ 可插入而 $x$ 不能插入。故若 $i$ 为出端，该点合计至少
$$
 U+V+|U-V|/2\ge 3U/2+V/2.
$$
对全部禁配积分得
$$
 Y\ge \tfrac32\langle B^+\rangle+\tfrac12\langle B^-\rangle
 \ge a\left(\tfrac32\overline{B^+}+\tfrac12\overline{B^-}\right). \tag{4}
$$
该式对每个 $s$ 使用同一原始定向，不要求 $U\ge V$。

令 $D=sD_i^+(x)$，$J=sD_i^-(x)$，空值上取零。记 $H=J-\max_j d_{ij,s}^-(x)$ 为入度删去最大来源后的余和，$d_{ij,s}^{\pm}$ 是激活后的局部度。写 $p_{1j}$ 为 $j$ 唯一阻挡的条件概率。由 PROOF.md 第 2 节的恢复估计，
$$
 B^+\ge Dt-\sum_j d_{ij,s}^+ p_{1j},\qquad
 B^-\ge Ht,\qquad t\ge D+J-L-O. \tag{5}
$$
第一式的误差平均不超过 $s^3 b\sqrt{c/n}/a$。证明如下。$p_{1j}\le s d_{ij}(x)/a$，其中右侧是未分向的原始度乘以 $s/a$。故在无序对 $ij$ 上合并两端，除去因子 $s^3/a$ 后的代价至多为
$$
 \int_{E_{ij}}\min(d_{ij}(x),d_{ji}(y))\,d\pi_{ij}
 \le p_{ij}^{3/2}.
$$
最后一步用 $\min(d,e)\le\sqrt{de}$、Cauchy 及 $\int_{E_{ij}}de\le p_{ij}^2$。这一步解释了为什么要按原始局部度定向。

## 4. 二阶项及保留的平方差

令 $\xi=\min(D,t)$，$I$ 是本值取自原分布的指示函数。$\overline D=s^2 b$，由 (5) 知 $\overline \xi\ge s^2b-Y/a$。置
$$
 V_s=\overline{(\xi-sbI)^2}+\overline{D(t-D)_+},\qquad
 Q_s=\overline{Ht}.
$$
逐点有 $Dt\ge \xi^2+D(t-D)_+$，而 $\overline I=s$，所以
$$
 \overline{Dt}\ge s^3 b^2-2sbY/a+V_s.
$$
代入 (4)、(5) 得到核心不等式
$$
 \boxed{\quad(1+3sb)Y\ge
 \frac32 a(s^3 b^2+V_s)+\frac a2 Q_s-\frac32 s^3 b\sqrt{c/n}.\quad} \tag{6}
$$
由于 $a=1-O(c)$，$b\le c/2$，一致地有
$$
 \int_0^1 Y\,\frac{ds}{s}\ge b^2/2+
 \tfrac14\int_0^1(V_s+Q_s)\,\frac{ds}{s}
 -O(c^3+c\sqrt{c/n}).
$$
这里 $a/(2(1+3sb))\ge1/4$ 在 $c\le1/8$ 成立，误差由 $s^3$ 控制。
又 $A(q)=1+q+2q^2+O(q^3)$，故 (2)、(3) 给
$$
 -n^{-1}\log Z\le c/2+c^2/2-b^2/2
 -(\inf_s a)\Delta/2-\tfrac14\int_0^1(V_s+Q_s)\frac{ds}{s}
 +O(c^3+c\sqrt{c/n}).
$$
用 $c/2-b=(c/n+\Delta)/2$ 及 $\inf a\ge .85$ 可得
$$
 -n^{-1}\log Z\le c/2+3c^2/8
 -\tfrac14\left(\Delta+\int_0^1(V_s+Q_s)\frac{ds}{s}\right)
 +O(c^3+c^2/n+c\sqrt{c/n}). \tag{7}
$$
至此得到普遍下界。反向的对称构造由 CONSTRUCTION.md 式 (2) 给出。小 $c$ 时比值 $\mathrm e\eta_n/h_n$ 一致小于 $1/2$，故 $1\le Z_n/h_n^n\le1+O(c^2)$，而 $\log h(c)=-c/2-3c^2/8+O(c^3)$。以 $c(1-1/n)$ 替换 $c$ 的误差为 $O(c/n)$。定理 3 得证。

## 5. 近最优系统必须如何分布禁配

在定理 4 的前提下，(7) 的误差为 $o(c^2)$，故 $\Delta=o(c^2)$，$\int(V_s+Q_s)ds/s=o(c^2)$。由 (2)、(3) 的上界及近最优假设还有 $\int Y ds/s=O(c^2)$。在 $[1/2,1]$ 上可选同一个 $s$，使
$$
 V_s+Q_s=o(c^2),\qquad Y=O(c^2).
$$
例如先在测度 $ds/s$ 下去掉 $Y$ 超过其区间平均值四倍的点，再在剩余集合上按 $V_s+Q_s$ 的平均选点。以下仅在这个 $s$ 上工作。

由 $0\le D-\xi\le L+O$ 以及平方差项，得到
$$
 \overline{|D-sbI|}\le Y/a+\sqrt{V_s}=o(c).
$$
除以 $s^2$ 就回到原始平均，且 $b=c/2+o(c)$，所以出度结论成立。把原始出度小于 $c/4$ 的值放入 $A_i$，它们的平均质量是 $o(1)$，其出度总平均为 $o(c)$。在激活的 $A_i$ 外，$D\ge c/8$，所以
$$
 \overline{\mathbf1_{A^c}J}\le
 \overline{\mathbf1_{A^c}(t-D)_+}+\overline{L+O}
 \le 8 V_s/c+Y/a=o(c).
$$
空值不产生任何项。除以 $s^2$ 得原始平均的入度集中结论。

最后由 $t\ge H-L-O$ 得 $H\le L+O+\sqrt{Ht}$，故 $\overline H\le Y/a+\sqrt{Q_s}=o(c)$。除以 $s^2$，每个收边值只留入度最大的来源部所删去的原始平均质量就为 $o(c)$。再删去从 $A_i$ 内出发及到达 $A_j$ 外的边，合计仍为 $o(c)$，并且出度的平均绝对改变量至多为上述删除量。定理 4 得证。

**可辨识的差别。** 递归星中，保留值的出度按其次序近似从 $c$ 线性降至零。对称构造中，每个普通值有相同出度，指向某部的标签则只有一个来源部。此解释仅作直观比较，严格的递归星差距已经由 CONSTRUCTION.md 独立给出。因为 $\log G(c)=-c/2-c^2/3+O(c^3)$，两者对数底数在二阶相差 $c^2/24$。
