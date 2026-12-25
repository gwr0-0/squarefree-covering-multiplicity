# 单目标标签系统的固定预算计数极限

本轮查新后得到的推导 [proved]，尚未独立审查，也未确认优先权。本文独立于小预算二阶证明，仅在扩展到超过 $1/4$ 的范围时有条件地调用另一份研究稿。

另见 [LABEL_FULL.md](LABEL_FULL.md)，它给出不依赖恢复比假设的扩大范围证明。本文件保留较短的第一种论证。

## 1. 适用范围

每个部 $V_i$ 的值划分为普通值 $C_i$ 与标签值 $L_{ij}$（$j\ne i$）。只允许 $L_{ij}$ 和 $C_j$ 之间出现禁配。它们之间可以是任意二部关系，每个标签可以只禁一部分普通值。不同方向的质量可以不相等。普通值之间、标签之间都相容。记 $a_i=\mu_i(C_i)$，$\ell_{ij}=\mu_i(L_{ij})$，$p_{ij}$ 是从 $L_{ij}$ 到 $C_j$ 的禁配质量，有
$$
 p_{ij}+p_{ji}\le c/n,\qquad p_{ij}\le\ell_{ij}a_j.
$$
此处 $p_{ij}$ 为单方向，与前稿记号不同。允许 $a_i=0$，在所有求和中忽略零质量原子。记此类系统的避让概率 $n$ 次方根的下确界为 $F_n^{\rm lab}(c)$，令 $h(c)=(1+\sqrt{1-2c})/2$。

**定理。** 固定 $0<c\le1/4$ 时
$$
 \lim_{n\to\infty} F_n^{\rm lab}(c)=h(c).
$$
更一般地，固定 $0<c\le 2\mathrm e/(1+\mathrm e)^2$，若此类系统所有子集的逐部恢复比对充分大的 $n$ 一致至少为某个 $\alpha(c)>0$，结论仍成立。由此前 .work/blocker_tails/APPLICATION.md 定理 3 的书面证明，若采纳该未审稿结果，则范围可扩至 $c\le .2835$。无条件的 $1/4$ 范围不依赖该稿。

## 2. 固定点与倒数平均

以下固定 $0<c<1/2$。令 $g_i^{(0)}=1$，引入连续参数 $0\le t\le1$，递推
$$
 g_i^{(k+1)}=1-t\sum_{j\ne i}p_{ij}/g_j^{(k)}.
$$
这些量单调不增（对 $k$），连续且正。记 $A_k=n^{-1}\sum 1/g_i^{(k)}$。有
$$
 A_k\le 1/h(tc(1-1/n)),\quad g_i^{(k)}\ge\sqrt{1-2c},\quad g_i^{(k)}\ge a_i.
$$
归纳证明。初值显然。由上一级倒数平均界，
$g_i^{(k+1)}\ge1-tc A_k\ge1-c/h(c)=\sqrt{1-2c}$。
由 $p_{ij}/g_j^{(k)}\le\ell_{ij}$ 得另一个下界。单调性由映射保序及初次迭代不增。设 $u_i=1/g_i^{(k+1)}$，则
$$
 A_{k+1}-1\le\frac tn\sum_{i<j}(p_{ij}+p_{ji})u_i u_j
 \le\frac{tc(1-1/n)}2 A_{k+1}^2.
$$
末步用 $\sum u_i^2\ge n A_{k+1}^2$。$A_{k+1}(0)=1$，对 $t>0$ 两个根始终分离，连续性排除跳到较大根一侧。也可直接注意在 $A_{k+1}=2$ 时不等式不成立。归纳完成。

取 $t=1$ 的迭代极限，得 $g_i=1-\sum_jp_{ij}/g_j$，且
$$
 \frac1n\sum_i\log g_i\ge-\log\left(\frac1n\sum_i1/g_i\right)
 \ge\log h(c(1-1/n)). \tag{1}
$$

## 3. 普通值随机化与计数

先给每部额外添加一个与一切相容的特殊标签，质量 $\varepsilon>0$，**不重新归一化**。记避让赋值的总权重 $Z_\varepsilon$，原概率为 $Z$。

独立抽取每个部的指示变量 $X_i$，它取普通值 $x\in C_i$ 的概率为 $\mu_i(x)/g_i$，取符号 $*$ 的概率为 $r_i/g_i$，其中 $r_i=g_i-a_i\ge0$。这一步只确定普通值，其余部稍后填入标签。对 $x\in C_j$ 记 $b_{ij}(x)$ 为 $L_{ij}$ 中与 $x$ 禁配的质量，$b_{ij}(*)=0$，故 $p_{ij}=\int_{C_j} b_{ij}(x)\,d\mu_j(x)$。给定普通值后，第 $i$ 部剩余的原标签质量为
$$
 T_i=1-a_i-\sum_{j\ne i} b_{ij}(X_j).
$$
这是精确等式，因为不同目标对应不相交的标签。它非负且独立于 $X_i$，$E T_i=r_i$。又由各 $X_j$ 独立，
$$
 \sum_i{\rm Var}(T_i)\le\sum_{i,j:i\ne j}\ell_{ij}p_{ij}/g_j
 \le c/\sqrt{1-2c}. \tag{2}
$$
关键是每个标签只指向一个部，因此 $\sum_j\ell_{ij}\le1$。

按普通值位置展开总权重，有
$$
 Z_\varepsilon\ge
 \left(\prod_i g_i\right)
 E\prod_{i:X_i=*}\frac{T_i+\varepsilon}{r_i}.
$$
当 $r_i=0$ 时 $X_i=*$ 不可能，这样的项从乘积中略去。此时右侧只统计部分赋值，仍是下界。其余项可直接逐个消去抽样概率中的 $r_i$ 和 $g_i$。由于标签之间无禁配，可以独立填入。由 Jensen、$T_i$ 与 $X_i$ 的独立性及 $\log(x+\varepsilon)$ 在非负轴上的二阶导数下界 $-1/\varepsilon^2$，
$$
 \log Z_\varepsilon-\sum_i\log g_i
 \ge\sum_{i:r_i>0}\frac{r_i}{g_i}
 \big(E\log(T_i+\varepsilon)-\log r_i\big)
 \ge-\frac{c}{2\sqrt{1-2c}\,\varepsilon^2}.
$$
用恢复比假设，对于任意 $U$ 有 $Z([n]\setminus U)\le \alpha^{-|U|} Z$。按额外标签的位置展开，
$$
 Z_\varepsilon=\sum_U \varepsilon^{|U|}Z([n]\setminus U)
 \le Z(1+\varepsilon/\alpha)^n .
$$
联用 (1)，取 $\varepsilon=n^{-1/3}$，得到
$$
 \frac1n\log Z\ge\log h(c(1-1/n))-
 \left(\alpha^{-1}+\frac{c}{2\sqrt{1-2c}}\right)n^{-1/3}.
$$
当 $c\le1/4$ 时可直接取 $\alpha=1/2$。按子集大小归纳，每个插入失败按阻挡部使用并集界，删除阻挡部后各项至多为 $2c/n$，总失败率至多 $2c$。因此下界在所述范围成立。

## 4. 上界及其限制

取 $a_i=h_n=h(c(1-1/n))$，每个标签质量 $(1-h_n)/(n-1)$，标签与目标部的所有普通值禁配。于是每对恰好 $c/n$，按标签部数 $k$ 得
$$
 Z=h_n^n+\sum_{k=2}^n\binom nk h_n^{n-k}
 ((k-1)(1-h_n)/(n-1))^k\le(n+1) h_n^n .
$$
最后一步用 $\binom nk\le(\mathrm e n/k)^k$ 和 $\mathrm e(1-h_n)/h_n\le1$。取根即得所需上界。

**向一般系统转移的充分条件。** 若在给定固定 $c$ 下，一般系统也有上述统一恢复比下界，且某个渐近最优序列可通过删除总禁配质量 $o(n)$ 变为本文系统，则该序列的对数底数趋于 $\log h(c)$。确实，依次删掉一个禁配点，原始质量为 $p$ 时，增量至多 $pZ([n]-i-j)\le pZ/\alpha^2$，这里的 $Z$ 与子集概率均来自该步删前系统。由于中间系统仍满足同一预算，逐步相加给出对数底数增量至多 $\sum p/(n\alpha^2)$。若只在一条子序列能做这种删除，则只得到该子序列结论；证明全体极限需要覆盖所有足够大的规模或排除所有坏子序列。

上轮 SMALL_C.md 的定理 4 确实给出这种删除后的形态，但其假设是 $c\to0$ 且 $nc\to\infty$。固定正 $c$ 的删除命题仍为 [open]。即使 $c\to0$，仅有 $o(c)$ 的平均删除量也不足以转移 $c^2$ 的精度。这里没有假设所有低计数系统天然具有单目标结构。
