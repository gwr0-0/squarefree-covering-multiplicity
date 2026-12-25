# 从平均度计数定理得到的逐对预算结论

2026-12-25，内部研究笔记。下文的换算与推论 [proved]，明确以 Sinity 的 Theorem 7.2 为外部前提。没有重新构建其 Lean 工程，也未独立审稿。优先权 [open]。

## 1. 设定与输入

每部独立按有限概率分布取一个值。去掉零权点。记 $E_{ij}$ 为禁配，$p_{ij}$ 为其原始乘积测度，$Z$ 为全体避让概率。设 $p_{ij}\le c/n$，并写
$$
d_{ij}(x)=\mu_j\{y:(x,y)\in E_{ij}\},\qquad L_i(x)=\max_{j\ne i}d_{ij}(x).
$$
此处限制的是一个取值对单个其他部的最大冲突概率，不限制该取值对所有部的总负载。

外部输入为 [Sinity, Counting independent transversals at twice the maximum degree, v13, Theorem 7.2](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/independent-transversals.tex#L1178-L1187)。[Lean 证明入口](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/AverageDegree.lean#L18-L54) 的参数为任意实数 $A>1,\varepsilon>0$，存在 $\delta>0$，对所有部数、等大部大小 $r$ 和实数 $d>0$，只要
$$
r\ge(A-\delta)d,\qquad
\text{每部平均度}\le d,\qquad
\text{每个点在任一其他部的度}\le\delta d,
$$
则独立横截集数至少为 $(d\exp(I(A)-\varepsilon))^n$，其中 $I(A)=A\log A-(A-1)\log(A-1)-1$。原文给出了等色冲突的尖锐构造。

## 2. 任意有限权重与精确渐近值

固定 $0<c<1$，记
$$
J(c)=\exp\!\int_0^1\log(1-ct)\,dt
=e^{-1}(1-c)^{-(1-c)/c}.
$$
对任意满足逐对预算且 $\max_{i,x} L_i(x)=o(1)$ 的系统序列，
$$
\liminf_{n\to\infty} Z^{1/n}\ge J(c).
$$
有同类序列达到这个极限。这里的“精确”是对满足渐近条件的序列而言。

**下界。** 更一般地，只要每部 $\sum_{j\ne i}p_{ij}\le c+o(1)$ 一致成立即足够。取 $c<c'<1$，在输入定理中令 $A=1/c'$，$d=c'r$。若每部是等权 $r$ 点，平均度为 $r\sum_j p_{ij}$，对单部的局部度为 $r d_{ij}(x)$。先固定 $c',\varepsilon$ 得 $\delta$，对充分大的 $n$ 两个度条件都有严格余量。于是
$$
Z^{1/n}\ge c'\exp(I(1/c')-\varepsilon)=J(c')e^{-\varepsilon}.
$$
有限有理权重可取各部共同分母，按分子复制原子。对实数权重，每个充分大的 $n$ 单独用同支撑有理权重逼近，有限多个条件保持严格余量，$Z$ 连续，取极限即可。无需同一个有理分母适用于一切 $n$。最后令 $c'\downarrow c,\varepsilon\downarrow0$。

**取等序列。** 取 $r=\lceil n/c\rceil$ 个等权颜色，每对只禁同色。每对质量和每个局部度概率均为 $1/r\le c/n$。故
$$
\frac1n\log Z=\frac1n\sum_{j=0}^{n-1}\log(1-j/r)\to\log J(c).
$$
这是原文分组构造取一组并适配逐对预算。式子及构造应归功于原文。

## 3. 允许少量例外部和例外取值

设原系统满足额外条件，存在与 $n$ 无关的 $a>0$，对任意子集 $S$ 和 $i\in S$ 都有 $Z(S)\ge aZ(S-i)$。若只知道
$$
\frac1n\sum_i\int L_i\,d\mu_i=o(1),
$$
第 2 节的下界仍然成立。

**证明。** 取 $t=t_n\downarrow0$（不必单调），使上述平均量至多为 $t^3$。去掉那些 $\mu_i(L_i>t)>t$ 的部，至多 $tn$ 个。余下 $m$ 部内各自限制到 $L_i\le t$ 并归一化。新系统的最大单部冲突概率至多 $t/(1-t)$，每部平均总负载至多 $c/(1-t)^2$。第 2 节的加强形式给 $\liminf (Z')^{1/m}\ge J(c)$。在原分布中先把余下各部都限制在保留集合，再用原系统的恢复比逐个补上被删部，得
$$
Z\ge a^{n-m}(1-t)^m Z'.
$$
由于 $m/n\to1$，结论成立。恢复比只对原始分布调用。

当 $0<c\le1/4$ 时，可无条件取 $a=1/2$。事实上
$$
Z(S)\ge Z(S-i)-\sum_{j\in S-i}p_{ij} Z(S-i-j)
\ge(1-2c)Z(S-i)
$$
由归纳成立。第一步中出现一项冲突时只保留不含这两个端点的避让条件，故可用独立性。若采用本地 .2815 稿的恢复比，结论可扩至该范围，取 $a=1-2c$。以下只用前一个范围。

## 4. 对一般极小计数的必要结构

**推论。** 固定 $0<c\le1/4$，$h(c)=(1+\sqrt{1-2c})/2$，$g=(h(c)+J(c))/2$。存在 $\theta,\eta,\kappa>0$ 和 $n_0$，只依赖于 $c$。对所有 $n\ge n_0$ 的逐对预算系统，若 $Z^{1/n}\le g$，则

1. 均匀随机选一部，再按该部原始分布选值，以至少 $\eta$ 的概率，该值与某一个其他部至少 $\theta$ 的质量禁配。
2. 以至少 $\kappa$ 的概率，该值在至少 $\kappa n$ 个其他部都有禁配邻点，这些邻点本身对该值所在部的冲突概率均至少为 $\theta$。

两项可以由不同取值实现。条件涵盖一般模型中逼近下确界的任意序列，不要求一般极限存在。

**比较两个底数。** 函数 $t\mapsto\log(1-ct)$ 严格凹，积分严格大于端点值平均，故 $J(c)>\sqrt{1-c}$。又 $2h(1-h)=c$ 给出 $1-c-h^2=(1-h)^2>0$。于是 $J(c)>h(c)$。

**为什么下确界足够小。** 取每部一个普通值，质量 $h_n=h(c(1-1/n))$。其余 $n-1$ 个标签各质量 $\ell=(1-h_n)/(n-1)$，各指向一个其他部，仅禁止与该部普通值同取。每对冲突质量为 $2h_n\ell=c/n$。若有 $m$ 个部取标签，则每个标签必须指向另一个取标签的部。因此
$$
 1\le Z/h_n^n=1+\sum_{m=1}^n\binom nm
 \left(\frac{(m-1)\ell}{h_n}\right)^m
 \le1+\sum_{m=1}^n\left(\frac{\mathrm e n\ell}{h_n}\right)^m .
$$
末项公比趋于 $\mathrm e(1-h)/h<1$，因 $h\ge(2+\sqrt2)/4>3/4$ 且 $\mathrm e<3$。故此例计数底数趋于 $h(c)$。这里只需要构造，无需假设标签极限定理或一般小预算定理。

**第一项。** 否则可在依次取 $\theta=\eta=1/k$ 时选出 $n_k\to\infty$ 的反例。此时平均 $L_i$ 至多 $2/k$。第 3 节给出下极限至少为 $J(c)>g$，矛盾。

**第二项。** 写 $A_{ij}=\{x:d_{ij}(x)\ge\theta\}$。对每个 $i\ne j$ 有 $\mu_i(A_{ij})\le c/(n\theta)$。另一方面，第一项给出
$$
 \sum_{i\ne j}\int_{A_{ij}}d_{ij}(x)\,d\mu_i(x)\ge n\theta\eta.
$$
改从另一端积分。令 $T_j(y)$ 为那些 $i$ 的数目，要求 $y$ 在 $A_{ij}$ 中有正质量邻集。每个这样的 $i$ 最多贡献 $c/(n\theta)$，故
$$
 \frac1n\sum_j\int\frac{T_j(y)}n\,d\mu_j(y)\ge\frac{\theta^2\eta}{c}.
$$
左边是 $[0,1]$ 随机变量的期望，取 $\kappa=\theta^2\eta/(2c)$ 即得。没有使用不同邻部之间的独立性。

**含义。** 在 $c=1/4$ 时，$J=64/(27\mathrm e)\simeq.87201053$，$h\simeq.85355339$，$g\simeq.86278196$。一般极小计数必须包含有方向差异的冲突。高局部度一端在指定部对上的质量是 $O(1/n)$，另一端必须同时连到线性多个部。没有得到极值系统二分、唯一目标或对称构造最优性。$\theta,\eta,\kappa$ 未在这里数值化。
