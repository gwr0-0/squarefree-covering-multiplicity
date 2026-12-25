# 每个取值都只涉及少量目标部时的计数尺度

2026-12-25，内部附注 [proved]，未独立审稿，优先权 [open]。动机来自 [Sinity, Avoiding conflicts, Theorem 9](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/local-lemma.tex#L495-L511) 的单目标假设与 [Two inequalities, Theorem 6.10](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/two-inequalities.tex#L515-L525) 的目标质量记法。下文自足。

设 $n$ 部独立有限概率空间，忽略零权点。对每个值 $x$，记 $T_i(x)$ 为在多少个其他部里存在与它禁配的正质量取值。固定 $0<c<1$，正整数 $D=D(n)=o(\sqrt n)$。要求
$$
p_{ij}\le\delta=c/n,\qquad E T_i(X_i)\le D\quad(\text{每个 }i).
$$
记 $Z$ 为避让概率。则充分大 $n$ 时
$$
\inf\log Z=-\frac D2\sqrt{cn}+O_c(D^2).
$$
即使把期望限制收紧成逐值 $T_i(x)\le D$，结论也一样。特别地，这里的极小 $n$ 次根趋于 1。若固定 $c>1$，即使逐值 $D=1$，充分大 $n$ 也有 $Z=0$。未讨论 $c=1$ 点。

## 1. 总质量和平方和

令 $w_{ij}$ 为部 $i$ 中能与部 $j$ 冲突的值的质量。则 $\sum_j w_{ij}\le D$ 且 $p_{ij}\le w_{ij}w_{ji}$。记 $d_i=\sum_jp_{ij}\le c$、$M=\sum_{i<j}p_{ij}$。由算术几何均值及柯西不等式，
$$
 M\le\sqrt\delta\sum_{i<j}\sqrt{w_{ij}w_{ji}}\le D\sqrt{cn}/2,
\qquad d_i^2\le D\sum_j p_{ij}^2/w_{ij}\le D\delta\sum_j w_{ji}.
$$
$0/0$ 项取零。求和得 $\sum_i d_i^2\le cD^2$。

## 2. 恢复比

令 $a=(1-c)/2>0$，$b=2\delta M/a^2=o(1)$，取 $n$ 足够大使 $b\le a$。对所有非空 $S$ 及 $i\in S$ 归纳证明
$$
 R_i(S):=Z(S)/Z(S-i)\ge1-\sum_{j\in S-i}\frac{p_{ij}}{1-d_j-b}
 \ge 1-d_i-b\ge a .
$$
单点直接成立。第一步由插入失败的并集界及真子集归纳，第二步由于
$$
\sum_{j\in S-i}\frac{p_{ij}}{1-d_j-b}
\le\frac{d_i+2\delta M/a}{1-b}\le d_i+b.
$$
这里把 $1/(1-d_j-b)$ 拆成 $1/(1-b)+d_j/((1-b)(1-d_j-b))$，并用 $\sum_j p_{ij}d_j\le2\delta M$ 和 $b(1-d_i-b)\ge ab=2\delta M/a$。

按编号插入，写 $y_i=\sum_{j<i}p_{ij}/(1-d_j-b)$。上式给 $y_i\le1-a$，直接还有 $y_i\le d_i/a$，且
$$
\sum_i y_i\le M+a^{-1}(\sum_i d_i^2+bM)=M+O_c(D^2).
$$
最后一步利用 $bM=2\delta M^2/a^2=O_c(D^2)$。由 $-\log(1-y)\le y+y^2/(2a)$（对 $0\le y\le1-a$ 积分），得 $-\log Z\le M+O_c(D^2)$。

## 3. 达到主项

取 $r=\lceil\sqrt{n/c}\rceil$，尽量分出整块，每块有 $rD+1$ 部，余下不到一块的部不设冲突。每块内的每一部将另外 $rD$ 部任意均分为 $r$ 组，每组 $D$ 部。该部独立均匀选一组。两部互选时且仅此时冲突。每对块内质量为 $1/r^2\le c/n$，每值恰有 $D$ 个目标。整块部数合计 $N=n-O(rD)$，故 $M=ND/(2r)=D\sqrt{cn}/2+O_c(D^2)$。

证明本构造 $-\log Z\ge M-O_c(D^2)$。按序插入部 $i$，令 $S$ 为此前各部，在其避让条件下再独立选 $i$。一个旧部与新部冲突的概率至少为 $(1-2D/r)/r^2$（仅对同块旧部 $j$）。事实上所有部的平均总负载至多 $D/r\le1/4$，删部并集归纳给恢复比至少 $1/2$。在 $S-j$ 的避让条件下，每个旧部的某个指定组被选的条件概率至多 $2/r$，因为可删该部后去掉约束。故 $j$ 选定指向 $i$ 的组时，另有旧部与它冲突的条件概率至多 $2D/r$。补回 $j$ 再条件化时分母至多为 1。独立的 $i$ 还须选中 $j$，得到所述下界。

两旧部 $j,k$ 同时与 $i$ 冲突要求它们在 $i$ 的同组，且三部选择三个指定值。忽略 $j,k$ 上的旧约束并用两次恢复比，条件概率至多 $4/r^3$，可能的无序对至多 $r\binom D2$。用二项容斥下界估计插入失败，再用 $-\log R\ge1-R$ 求和，
$$
 -\log Z\ge(1-2D/r)M-4n\binom D2/r^2=M-O_c(D^2).
$$
这就得到匹配主项。

最后，$c>1$ 时取一个中心部均匀选择其余 $n-1$ 部之一，叶部各只有一个值，中心选哪部便与哪部冲突。每对至多 $1/(n-1)\le c/n$（充分大 $n$），每值仅一个目标，且总有冲突。

这项限制对所有取值计目标。若只限制标签一侧，另一侧的普通值可能面对 $n-1$ 个部，本引理就不适用。
