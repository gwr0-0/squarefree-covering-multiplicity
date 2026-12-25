# 只优化旧稿的聚合不等式为什么不足以到达 .275

这是关于一组明确写出的必要条件的限制 [proved]，使用 725 个有理区间的有限比较 [verified]。结论只涉及下述代数松弛。它不限制真实系统，也不限制利用旧稿逐点信息的其他论证。

## 1. 保留哪些条件

一般化旧稿 pair_0272 的参数，固定
\[
 c\ge .275,\qquad 1<B<1/c,\qquad a=1-Bc,\qquad
 0<r<1,\quad 0\le\beta\le r/2,\quad k=ar(2-r).
\]
若 $c\ge1$ 参数区间为空。旧稿使用 $2\beta<r$。下文甚至允许更宽的端点和不满足逐点引理其余门槛的参数。

用 $x_i=z_i/z,\ y_{ij}=z_{ij}/z,\ \delta=c/n$。考虑以下条件。

1. $\sum_i x_i>Bn$，$1\le x_i\le1/(1-B(n-1)\delta)$。对各对有 $y_{ij}=y_{ji}\ge\max(x_i,x_j)$，$x_i/y_{ij}\ge1-B(n-2)\delta$，以及 $\sum_{j\ne i}y_{ij}\le B(n-1)x_i$。
2. $Q_{ij}=\min(x_i,x_j)/y_{ij}-a$，$P=\delta\sum_{i<j}y_{ij}Q_{ij}/\sum_i x_i$。保留旧稿逐点合并之后的总量不等式，甚至保留实际调和比。对固定有限误差系数 $C\ge0$，
   \[
   \beta P\le
    (1+ar^2)\frac n{\sum_i x_i}-1+
    [(2-k)\delta+C\delta^2]\frac{\sum_{i<j} y_{ij}}{\sum_i x_i}. \tag{A}
   \]
   允许同时保留 $\beta=0,C=1/k$ 的旧估计。
3. 对每个非空子集 $H$，写 $F=|H|/n$，
   \[
    X_H=\frac{\delta\sum_{\{i,j\}\subseteq H}y_{ij}}{\sum_{i\in H}x_i},
    \qquad \eta_H=\frac{|H|}{\sum_{i\in H}x_i}-a.
   \]
   保留旧稿的完整非线性式 (6)、(7)，即
   \[
   a(X_H-\eta_H)_+^2\le\eta_H+\sqrt\delta X_H,\qquad
   2X_H\ge1-a-\eta_H-(1-F)c/a. \tag{B}
   \]
   所有由这些条件逻辑推出的排序前缀、切线和对角恒等式也自动适用。

**命题.** 每一组固定参数下，所有充分大的 $n$ 均有满足以上条件的数值。因而仅从这些条件出发，哪怕把切线和排序积分做到精确，也不能排除失败分支。并未证明全部旧方法存在相同障碍。

## 2. 构造与验算

令 $t=Bc,\ s=aB=t(1-t)/c,\ h=1-s$。有 $.275<t<1$，$s\le1/(4c)<1$。取
\[
 x_i=B+1/n=:x,\qquad y_{ij}=Bx .
\]
条件 1 对充分大 $n$ 成立，因为 $1/B>a$，各行总和取等。令 $\eta_*=1/B-a=ch/t>0$。则
\[
 Q_{ij}=\eta_*,\quad P=\tfrac{t}{2}(1-1/n)\eta_*,
 \quad X_H=\tfrac t2(F-1/n),\quad \eta_H=1/x-a\to\eta_* .
\]
(B) 第二式左减右，在极限下等于
\[
 \eta_*+(1-F)(c/a-t)\ge\eta_*,
\]
其中 $c/a\ge t$ 来自 $s\le1$。有限误差与 $H$ 无关。第一式只需
\[
 \eta_*-(1-t)(t/2-\eta_*)_+^2>0. \tag{C}
\]
(A) 右减左乘 $B$，取极限，由 $\beta\le r/2$ 得下界
\[
 h+\left(1-t+\tfrac12ts\right)r^2-\frac{t(1+3s)}4r. \tag{D}
\]
该式只用了 $2\sum_{i<j}y_{ij}=B(n-1)\sum_i x_i$，没有丢失有限情形中的对角线。误差项 $C$ 对极限没有影响。

## 3. 两个严格正间隙

下述检查见 old_limit.py。对变量 $t=Bc$，把其所在的区间 $[.275,1]$ 分成 725 个闭区间 $[l,u]$，长度均为 $.001$。置
\[
 \bar s=u(1-l)/.275,\quad H_0=1-\bar s>0,\quad
 e_0=.275H_0/u.
\]
则 $s\le\bar s,\ \eta_*\ge e_0$。因此 (C) 至少为
\[
 e_0-(1-l)(u/2-e_0)_+^2>1/50.
\]
(D) 关于 $s$ 的偏导是 $-1+tr^2/2-3tr/4<0$，故先取 $\bar s$ 得下界，进而至少为
\[
 H_0+A r^2-Lr,\qquad A=1-u+l\bar s/2,\qquad L=u(1+3\bar s)/4 .
\]
在 $[0,1]$ 上于 $r=\min(1,L/(2A))$ 取最小值，逐段严格大于 $1/250$。全部比较用有理数完成。两间隙保证 (A)、(B) 在充分大 $n$ 时均成立，包括所有 $H$。证毕。

这个数值模型没有指定概率空间，也没有给出可实现的 $u,v,\rho$。新证明中关于唯一阻挡事件的两方向等式是在取总量之前使用的，未包含在上述松弛内。因而这里的限制与新稿的 $.2815$ 相容。
