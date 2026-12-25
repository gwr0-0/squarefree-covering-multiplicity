# 软冲突与小预算硬禁配的二阶比较

2026-12-25。以下推论 [proved] 以 Sinity 的 [Soft conflicts, v2, Theorem 1.2](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/paper/soft-conflicts.tex#L222-L251) 为前提。[Lean 证明入口](https://github.com/Sinity/independent-transversals/blob/dfcb3922e895d14023f0d95d94cae75f10e75522/lean-soft-conflicts/Check.lean#L81-L141)。未独立审稿。

## 1. 同一根式

沿用外部定理的每部 $2d$ 个等权值，$n\ge3$。为避免与预算 $c$ 混淆，把该文的冲突函数记为 $f_{ij}(x,y)\in[0,1]$，反向取转置。写 $r_{ij}(x)=E_y f_{ij}(x,y)$、$q_{ij}=E f_{ij}$、$M=\sum_{i<j} q_{ij}$。假设每个值 $\sum_j r_{ij}(x)\le1/2$，令
$$
Z_u=E\prod_{i<j}(1-u f_{ij}(X_i,X_j)).
$$
原定理给出 $0\le u\le1/220$ 时 $Z_u\ge a^n+(1-a)^n$，$a=(1+\sqrt{1-u})/2$。写 $u=2c$，则 $a=h(c)$ 且
$$
\log h(c)=-c/2-3c^2/8+O(c^3).
$$
原文在 Theorem 1.2 前后还明确写出 $-u/4-3u^2/32$ 和二阶稳定性思路。稿件应引用这一近邻。

## 2. 加上逐对预算后的严格差距

把软模型实现为硬禁配，每对另取独立随机数，以概率 $u f_{ij}(x,y)$ 触发禁配。可把每对的随机数归到较小编号部的取值中，各部仍独立。只用有限个阈值，可将各随机数按阈值分段成有限加权值。避让概率仍为 $Z_u$，每对禁配质量恰为 $u q_{ij}$。若要求 $u=2c>0$ 且每对至多 $c/n$，就必须 $q_{ij}\le1/(2n)$。原文取等环有相邻对 $q_{ij}=1/4$，不满足这个条件。

更强的是，对这个自然实现且 $0<c\le1/440$，有
$$
\boxed{\frac1n\log Z_{2c}\ge\log h(c)
  +\frac{c^2}{8}(1-440c)(1-2/n).}
$$

**推导。** 原文每对的缺损量为（略去下标，$r=r_{ij}(x), s=r_{ji}(y)$）
$$
\Delta=E\big[f(2(1/2-r)(1/2-s)+1/4-rs)+(1-f)rs\big].
$$
其中 $r,s\le1/2$，$0\le f\le1$ 且 $E(rs)=q^2$，所以
$$
\Delta\ge q/4-E(frs)\ge q/4-q^2\ge q(1/4-1/(2n)).
$$
由外部 Theorem 1.2，
$$
\log Z_u\ge \log(a^n+(1-a)^n)+u(n/4-M)
+\tfrac12 u^2(1-220u)\sum_{i<j}\Delta_{ij}.
$$
$M\le n/4$。代入缺损下界后，后两项之和随 $M$ 递减，取 $M=n/4$ 仍为下界。除以 $n$ 再代入 $u=2c$ 即得。只在 $1-220u\ge0$ 使用缺损下界。

因此，当 $c\downarrow0,n\to\infty$ 时，满足这些额外条件的软模型，其每部对数至少为 $-c/2-c^2/4-O(c^3+c^2/n)$。这里没有证明 $1/4$ 尖锐。与硬禁配一般极值工作稿的 $-3c^2/8$ 有严格二阶间隙。这个比较只排除了上述逐对独立随机化实现作为匹配例。直接令原文 $u=1$ 超出定理范围，直接令 $f_{ij}=\mathbf1_{E_{ij}}/(2c)$ 又违反 $f_{ij}\le1$。其他归约仍为 [open]。
