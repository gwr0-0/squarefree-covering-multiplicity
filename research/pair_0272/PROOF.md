# 完全图逐对禁配的延拓比与计数

本稿是对早期 .27185 版本独立审稿之后的新推导，未经过新一轮独立审查，未纳入仓库检查点。存在性部分给出书面证明 [proved]。计数部分给出区间归纳和积分证明 [proved]，最后一步有理数求和由 activation.py 核对 [verified]。证明不需要标量最优系数的五次方程，也不需要先前的计数积分。未作新一轮优先权检索。

## 定理

设 $n\ge2$。独立地从有限概率空间 $(V_i,\mu_i)$ 抽样。对每对部指定禁配关系 $E_{ij}$，反向取转置。记 $\pi_{ij}=\mu_i\otimes\mu_j$。若
\[
 \pi_{ij}(E_{ij})\le \delta=c/n,\qquad c=34/125=0.272,
\]
则对所有 $S\subseteq[n]$，避开 $S$ 内全部禁配的概率 $Z(S)$ 满足
\[
 W(S):=\sum_{i\in S} Z(S-i)\le 2|S| Z(S),\qquad
 Z(S)\ge(409/500)^{|S|}=0.818^{|S|}.
\]
对 $i\in S$ 另有 $R_i(S):=Z(S)/Z(S-i)\ge 1-2(|S|-1)\delta$。特别地，以无横截集系统的最小允许密度的上确界定义 $d_{\rm crit}$，则 $d_{\rm crit}(K_n)\le 1-0.272/n$。等权且每部有 $T$ 个点时，至少有 $(0.818T)^n$ 个独立横截集。

文中 $S-i=S\setminus\{i\}$，$Z(\varnothing)=1$，$W(\varnothing)=0$。有限小数一律精确。开始证明时暂不考虑计数结论。

## 1. 删除与恢复

用归纳法证明 $Z(S)>0$、$R_i(S)$ 下界和 $W(S)$ 上界。记
\[
 B=2,\quad r=.35,\quad a=1-Bc=.456,\quad k=ar(2-r)=.26334,
 \quad L=1-a=.544,\quad h=1-aB=.088.
\]
只须对全体 $S=[n]$ 证明归纳步。真子集 $U$ 的预算 $c/n\le c/|U|$，因此可调用较小规模的调和上界；单点情形直接成立。对每个非空 $U\subseteq S$，令 $m=|U|$，插入 $i$ 失败时按阻挡部 $j$ 取并集界，丢掉其余涉及 $i,j$ 的限制，保留 $U-i-j$ 的全部限制。于是
\[
 Z(U-i)-Z(U)\le\delta W(U-i)\le B(m-1)\delta Z(U-i).
\]
首个不等式已对 $i$ 的值积分。故 $Z(U)>0$，$R_i(U)\ge 1-B(m-1)\delta\ge a$。反设 $W(S)>BnZ(S)$。

下文 $z=Z(S),\ z_i=Z(S-i),\ z_{ij}=Z(S-i-j),\ W=W(S)$。用 $P_U$ 表示条件于 $U$ 内避让成功的概率律。对 $x\in V_i$ 写 $t_i(x)$ 为在 $P_{S-i}$ 下 $x$ 受阻的概率，$u_i^j(x)$ 为在 $P_{S-i-j}$ 下 $x$ 可插入的概率。记 $d_{ij}(x)=\mu_j\{y:(x,y)\in E_{ij}\}$。在一对点上简记
\[
 t=t_i(x),\ s=t_j(y),\ u=u_i^j(x),\ v=u_j^i(y),\ d=d_{ij}(x),\ e=d_{ji}(y).
\]
在 $P_{S-i-j}$ 下加一个独立的 $j$ 值，插入成功的概率为 $z_i/z_{ij}=R_j(S-i)$，成功后服从 $P_{S-i}$。若 $x$ 受阻，或旧赋值已经阻挡它，或新值与之禁配。因此
\[
 a t\le (z_i/z_{ij})t\le1-u+d,\qquad
 a s\le (z_j/z_{ij})s\le1-v+e. \tag{1}
\]
同理，对任意 $F_{ij}\subseteq E_{ij}$ 及非负函数 $w$，
\[
 z_i\int w(x)P_{S-i}((x,X_j)\in F_{ij})\,d\mu_i(x)
 =z_{ij}\int_{F_{ij}}w(x)v\,d\pi_{ij}.\tag{2}
\]
右边检查新值 $y$ 能否插入旧赋值。另有 $\int_{E_{ij}}de\,d\pi_{ij}\le\delta^2$，因为扩大到整个乘积空间后两因子分离。

## 2. 每对的共同余量

记 $A(t)=(k-at)_+$，$g(t)=1-A(t)$，$\sigma(t)=tg(t)-t+ar^2(1-t)$。在 $at<k$ 时 $\sigma(t)=a(t-r)^2$，其余时 $\sigma(t)=ar^2(1-t)$。置
\[
 G=2-k+de/k-g(t)v-g(s)u .
\]
先证明
\[
 G\ge (1-k)(k-d)_+(k-e)_+/k\ge0.\tag{3}
\]
写 $U=1-u,V=1-v$。则 $2-g(t)v-g(s)u=U+V+(1-V)A(t)+(1-U)A(s)$ 逐变量不减。由 (1)，$U+A(t)\ge p=(k-d)_+$、$V+A(s)\ge q=(k-e)_+$。将各组变量减小到组内和分别为 $p,q$，交叉减项 $VA(t)+UA(s)$ 至多为 $pq$。故原式至少为 $p+q-pq=k-\min(d,k)\min(e,k)/k+(1-k)pq/k$，即得 (3)。

**新估计。** 每一对的两个恢复比共用分母 $z_{ij}$。定义
\[
 Q_{ij}=\min(z_i,z_j)/z_{ij}-a\in[0,L],\quad
 \beta=.15,\quad f(t)=L(\beta-t/2)_+,\quad w(t)=g(t)-f(t).
\]
则 $0\le w\le1$，且
\[
 tw(t)\ge t-ar^2(1-t),\qquad
 w(t)v+w(s)u\le 2-k+Cde-\beta Q_{ij},\quad C=1/k+1/[2k(1-k)].\tag{4}
\]
事实上 $g\ge1-k>2L\beta$。在 $t<2\beta<r$ 时，$\sigma(t)-tf(t)=(a+L/2)t^2-(2ar+L\beta)t+ar^2$ 判别式为负。其余情形 $f=0$，给出第一式。

对第二式，因对称可设 $d\le e$，记 $Q=Q_{ij}$。由 (1) 和 $A(t)\ge k-at$，
\[
 G=(1-u)+A(t)-k+(1-v)g(t)+uA(s)+de/k
 \ge Qt+(1-v)g(t)-d(1-e/k).
\]
若 $e\ge k$ 则最后的减项无害。若 $e<k$ 且 $d\le k(1-k)/(2-k)$，由 $d\le(1-k)(k-d)$ 及 (3) 得 $d(1-e/k)\le G$。剩下情形 $e\ge d>k(1-k)/(2-k)$，所以 $d(1-e/k)=de(1/e-1/k)\le de/[k(1-k)]$。三者均给出
\[
 2G+de/[k(1-k)]\ge Qt+(1-v)g(t).
\]
将右边折半后加 $vf(t)+uf(s)$，利用 $g(t)/2\ge f(t)$，得到至少 $Qt/2+f(t)\ge\beta Q$。这证明了 (4)。该推导没有要求两个恢复比相等。取较小值使 $Q_{ij}$ 在整个禁配关系上固定，即使比较 $d,e$ 选出的方向在不同点上改变，仍可将这份余量提出积分。

## 3. 失败集允许的总余量

对 $w$ 用 (4) 第一式，并注意 $\int(1-t_i)d\mu_i=z/z_i$。再用并集界和 (2) 合并同一无序对的两个方向。得到
\[
 W-(1+ar^2)nz
 \le\sum_i z_i\int w(t_i)t_i\,d\mu_i
 \le\sum_{i<j} z_{ij}\int_{E_{ij}}(w(t)v+w(s)u)\,d\pi_{ij}.
\]
对每对应用 (4)，得到
\[
 z_{ij}\int_{E_{ij}}(w(t)v+w(s)u)\,d\pi_{ij}
 \le z_{ij}\big[(2-k-\beta Q_{ij})\delta+C\delta^2\big].
\]
这里 $2-k-\beta Q_{ij}>0$，所以可对括号内的整个一次项用 $\delta$。又 $2\sum_{i<j}z_{ij}=\sum_i W(S-i)\le B(n-1)W$。故对
\[
 D=(1+ar^2)/B-1+Bc(2-k)/2=.00030152,
 \qquad P=\frac{\delta}{W}\sum_{i<j}z_{ij}Q_{ij},
\]
反设 $nz/W<1/B$ 与 (4) 给
\[
 \beta P<D-\frac{Bc}{2n}(2-k-cC)-\frac{Bc^2 C}{2n^2}<D,\tag{5}
\]
其中 $2-k-cC>0$。展开时用到 $\frac{B(n-1)}{2}[(2-k)\delta+C\delta^2]=\frac{Bc}2(2-k)-\frac{Bc}{2n}(2-k-cC)-\frac{Bc^2C}{2n^2}$。另一方面，改用 $g$ 及 (3) 可在同一推导中取 $\beta=0,C=1/k$，故
\[
 0<D-b/n,\qquad b=Bc(2-k-c/k)/2>634D.
\]
于是 $n\ge635$ 且 $\sqrt\delta<.021$。较小规模到这里已矛盾。

## 4. 任意子集的平均延拓比余量

令 $H\subseteq S$ 为任意非空子集，$W_H=\sum_{i\in H}z_i$，记
\[
 X=\frac{\delta}{W_H}\sum_{\{i,j\}\subseteq H}z_{ij},\qquad
 \eta=\frac{1}{W_H}\sum_{i\in H} z_i(R_i(S)-a).
\]
以下改写旧稿 STABILITY.md 式 (3)。这里允许 $H=S$，因为只调用 $S-i$ 上的调和界。用加权平均 $\eta$ 取代逐个部的统一上界。我们证明
\[
 a(X-\eta)_+^2\le\eta+\sqrt\delta X.\tag{6}
\]

记 $p_i^{\rm all}(x)$ 为 $P_{S-i}$ 下阻挡 $x$ 的部数的期望。定义
\[
 O_i=z_i\int(p_i^{\rm all}-t_i)d\mu_i,\qquad
 D_{ij}=z_{ij}(\delta-\int_{E_{ij}}v\,d\pi_{ij}).
\]
二者非负。由 (2) 和真子集归纳，
\[
 O_i+\sum_{j\ne i}D_{ij}=\delta W(S-i)-z_i(1-R_i(S))
 \le z_i(R_i(S)-a).
\]
故对 $i\in H$ 的总预算至多 $\eta W_H$。

在 $H$ 内将每个禁配点沿 $d\le e$ 的方向定向，平手按固定次序。所得子关系满足 $F_{ij}\dot\cup F_{ji}^{\mathsf T}=E_{ij}$。对 $i\in H$ 仅计这些从 $i$ 出发的阻挡，令 $p_i,q_i$ 分别为其次数期望和至少一次概率。逐点 $q_i\le t_i, q_i\le p_i$，且 $p_i-q_i\le p_i^{\rm all}-t_i$，因为重复次数 $(N-1)_+$ 随实际次数不减。由 (2)，从 $\delta z_{ij}$ 减去两个定向积分的损失恰为
\[
 z_{ij}\left[\delta-\pi_{ij}(E_{ij})
 +\int_{F_{ij}}(1-v)\,d\pi_{ij}
 +\int_{F_{ji}^{\mathsf T}}(1-u)\,d\pi_{ij}\right]\le D_{ij}+D_{ji}.
\]
右边包含两份非负的质量差额，并将两个损失积分各自扩展到全对禁配。再减去重复次数，得到
\[
 \sum_{i\in H}z_i\int q_i\,d\mu_i\ge W_H(X-\eta).
\]
由 $t_i p_i\ge q_i^2$ 和总质量为 $W_H$ 的加权柯西不等式，
\[
 \sum_{i\in H}z_i\int t_i p_i\,d\mu_i\ge W_H(X-\eta)_+^2 .
\]
反向用 (2) 和 (1)，
\[
 a\sum_{i\in H}z_i\int t_i p_i\,d\mu_i
 \le\sum_{i\ne j\in H}z_{ij}\int_{F_{ij}}(1-u+d)\,d\pi_{ij}.
\]
其中 $1-u$ 在每个定向子域由反向 $D_{ji}$ 支付，总和至多 $\eta W_H$。每对 $d$ 项合并为 $\min(d,e)$，其积分至多 $\sqrt{\pi_{ij}(E_{ij})\int_{E_{ij}}de\,d\pi_{ij}}\le\delta^{3/2}$。故上界为 $W_H(\eta+\sqrt\delta X)$，得到 (6)。同一预算分别用于下界和上界，没有将两边损失相加后再使用一次预算。

还需要一个与 $H$ 大小有关的下界。由预算恒等式的非负性，$\delta W(S-i)\ge z_i(1-R_i(S))$。对 $i\in H$ 求和，减掉所有 $j\notin H$ 的项，每项 $z_{ij}\le z_i/a$。若 $F=|H|/n$，则
\[
 2X\ge L-\eta-(1-F)c/a.\tag{7}
\]

## 5. 对排序后的所有前缀积分

令
\[
 x_i=z_i/z,\quad y_{ij}=z_{ij}/z,\quad l_i=1-a x_i\in[0,L],
 \qquad \ell=n^{-1}\sum_i l_i < h.
\]
最后一步用 $W>Bnz$。由 $R_i(S)=1/x_i$，若 $\bar l_H$ 表示 $H$ 内 $l_i$ 的算术平均，则
\[
 \eta=a\bar l_H/(1-\bar l_H),\qquad \bar l_H=\eta/(a+\eta).
\]
在 (6) 用 $(X-\eta)_+^2\ge 2p(X-\eta)-p^2$，取 $p=.16$，$s_0=.021$，$b_0=2ap-s_0>0$。结合 (7) 得
\[
 (2+6ap-s_0)\eta\ge b_0(L-c/a+Fc/a)-2ap^2.
\]
写成 $\eta\ge m_1 F+m_0$。直接比较得 $0<-m_0/m_1<.41$，$m_1/(a+m_0+m_1)>.064$。对非负右端使用 $\eta/(a+\eta)$ 的单调性，再把代入后的分母放大到 $a+m_0+m_1$。故任意非空 $H$ 有
\[
 \bar l_H\ge .064(F-.41)_+ .\tag{8}
\]

将 $l_i$ 由小到大排列，令 $q(u)$ 在 $((i-1)/n,i/n]$ 上取第 $i$ 小的值。定义 $\mathcal A(F)=\int_0^F q(u)\,du$。对每个网格点 $F=j/n$，取前 $j$ 项作 $H$，由 (8) 得
\[
 \mathcal A(F)\ge .064F(F-.41)_+ .
\]
零点显然成立；右边凸且左边在相邻网格点间线性，所以整段成立。另由 $q\le L$ 有 $\mathcal A(F)\ge\ell-L(1-F)$。在 $.9$ 处分段积分，有放回抽两次的最小值均值满足
\[
 E:=n^{-2}\sum_{i,j}\min(l_i,l_j)
 =2\int_0^1(1-u)q(u)\,du=2\int_0^1 \mathcal A(F)\,dF
 \ge J+.2\ell-.01L,
 \quad J=2\int_{.41}^{.9}.064 F(F-.41)\,dF=\frac{530621}{46875000}.
\]
第一等式后的积分由两个独立均匀数中较小者的密度得到，已经包含对角线。

现在回到 (5)。对角线必须扣除一次。由 $\min(x_i,x_j)=(1-\max(l_i,l_j))/a$ 和 $2\sum_{i<j}y_{ij}\le B(n-1)\sum_i x_i$，
\[
\begin{aligned}
 \frac{2a}{n^2}\sum_{i<j}\big(\min(x_i,x_j)-a y_{ij}\big)
 &\ge 1-2\ell+E-\frac{1-\ell}{n}
        -aB(1-1/n)(1-\ell)\\
 &=h-(1+h)\ell+E-h(1-\ell)/n\\
 &\ge J+.2h-.01L-h^2-h/635>.0155 .
\end{aligned}
\]
末行先用 $E$ 的下界，再用 $0\le\ell<h$ 和 $.2-(1+h)<0$。由于 $z_{ij}Q_{ij}=z(\min(x_i,x_j)-a y_{ij})$，$W=nz(1-\ell)/a$，故
\[
 \beta P>\frac{\beta c}{2(1-\ell)}.0155
 \ge .0003162 > .00030152 =D ,
\]
与 (5) 矛盾。归纳完成。这一步将同一对的两个恢复比与全体 $R_i(S)$ 的排序联系起来。没有假定 $R_j(S-i)$ 等于 $R_j(S)$，也没有假定删除后的各部独立。

## 6. 保留空值贡献的计数证明

固定非空 $S$，$m=|S|$。给每部以概率 $1-t$ 取全相容的空值，以概率 $t$ 独立按原分布抽取，定义 $Z_t,W_t$。在不同部使用分开的激活参数，避让概率逐变量仿射，每个参数取零对应删除该部。因此沿对角线
\[
 tZ_t'(S)=mZ_t(S)-W_t(S),\quad
 -\frac{\log Z(S)}{m}=\int_0^1\left(\frac{W_t(S)}{mZ_t(S)}-1\right)\frac{dt}{t}.\tag{9}
\]
$Z_0=1$，正性由前五节给出。预算分母的 $n$ 始终是原系统的部数。本节的 $t$ 表示激活概率，第二节权重函数的自变量仍取各原子的受阻概率。

**分段归纳。** 固定 $0<T\le1$，写 $w_0=cT^2$。令 $B_T>1$，$a_T=1-B_T w_0>0$，$0<r_T<1$，$k_T=a_T r_T(2-r_T)$，$y_T=B_T^2 w_0/2$。若
\[
 w_0\le k_T(2-k_T),\qquad
 1+a_T r_T^2+y_T(2-k_T)\le B_T(1+(1-T)a_T r_T^2),\tag{10}
\]
则任意 $0\le t\le T$ 和非空子集均有 $W_t(S)\le B_T m Z_t(S)$。

证明时固定 $T,t$，在所有子集上归纳，暂略参数下标。实际逐对质量至多 $w_0/n=:\delta'$。单点显然。用第一节的插入并集界和真子集归纳得到所有相关恢复比至少为 $a_T$。用第二节的 $g$ 和 (3)，将 $a,r,k$ 换为本段参数。空值的受阻概率为零，在 $\sigma(0)$ 处的余量恰为 $a_T r_T^2$。其质量至少为 $1-T$。其余点仍满足 $\sigma\ge0$。因此按第三节对 $g$ 求和，
\[
 [1+(1-T)a_T r_T^2]W_t(S)-(1+a_T r_T^2)m Z_t(S)
 \le \frac{B_T(m-1)}2\big((2-k_T)\delta'+(\delta')^2/k_T\big)W_t(S)
 \le \frac{B_T w_0}2(2-k_T) W_t(S).
\]
最后一步由 $(1-1/n)(2-k_T+w_0/(nk_T))\le 2-k_T$。移项后用 (10) 即得结论。

**可复核求和。** 取 $N=32768$。首段 $[0,1/N]$ 用前五节的调和上界 $2$ 及插入并集界，可得每个 $R_i\ge1-2ct^2$，这里使用的是实际预算 $ct^2/n$。由 $W_t/(mZ_t)=m^{-1}\sum_i 1/R_i$，首段对 (9) 的贡献至多
\[
 \int_0^{1/N}\frac{2ct}{1-2c/N^2}\,dt=\frac{c}{N^2-2c}.
\]对其余每段 $[(j-1)/N,j/N]$ 取 $T=j/N$。在 $B_T=d/10^9\in(1,2)$ 上试取
\[
 r_T=\frac{y_T}{1+y_T-B_T(1-T)}.
\]
只使用通过 (10) 与全部参数范围检查的值；也可直接使用全域上界 $B_T=2$，此时无需 (10)。附带的 activation.py 用整数二分提出候选值，随后逐段用有理数检查。二分无需任何单调性或最优性假设。

每段贡献至多 $(B_T-1)\log(j/(j-1))\le (B_T-1)/(j-1)$。把右端逐项向上舍入到 $10^{-14}$ 的整数倍。32,767 个非首段中有 9 段直接用 2，其余均满足 (10)。合计首段和其余上界为
\[
 \frac{168499585802116798361857}{838860799575000000000000}
 <.20089
 <2\sum_{i=0}^{3}\frac{(91/909)^{2i+1}}{2i+1}
 <\log(500/409).
\]
末项用 $\log x=2\operatorname{arctanh}((x-1)/(x+1))$ 的正项展开。由 (9) 得非空 $S$ 上 $Z(S)>(409/500)^m$，空集取等。这里的分段是对连续区间作统一比较，不依赖采样误差。

## 7. 计数极值的比较与正则性

设 $F_n(c)$ 是全部满足预算 $c/n$ 的 $n$ 部系统的 $Z([n])^{1/n}$ 下确界。在 $c=.272$ 处，结合次临界星构造，
\[
 .818\le\liminf_{n\to\infty} F_n(c)\le\limsup_{n\to\infty} F_n(c)
 \le G(c)=\exp\!\left[-\frac12-\frac{1-2c}{4c}\log(1-2c)\right]<.84293 .
\]
这里 $G(c)$ 为构造的计数底数，与第 2 节逐边余量 $G$ 分开使用。沿用 [Nagy 2011, Construction 5.1](https://doi.org/10.37236/533) 的递归思想，任取 $0<c<1/2$，置 $\delta=c/n$、$h_1=1$、$h_{i+1}=h_i-\delta/h_i$。平方后递推为 $h_{i+1}^2=h_i^2-2\delta+\delta^2/h_i^2$，归纳得 $h_i^2\ge1-2(i-1)\delta>\delta$ 以及 $h_i>0$。第 $j$ 部有一个质量 $h_j$ 的保留值和各质量 $\delta/h_i$ 的标号 $i<j$ 的值，总质量由望远镜求和等于 1。对 $i<j$ 仅禁止第 $i$ 部的保留值与第 $j$ 部标号 $i$ 的值相配，每对恰用 $\delta$。第一部强制保留，逐部归纳得避让当且仅当全取保留值。因此 $Z=\prod_i h_i$。误差 $0\le h_i^2-[1-2(i-1)\delta]\le n\delta^2/(1-2c)$ 一致，故 $n^{-1}\log Z\to\frac12\int_0^1\log(1-2cx)\,dx=\log G(c)$。取下确界得所述上界。second_check.py 另核对 $.84292<G(.272)<.84293$。

**推论。** 固定 $n$，$F_n$ 随 $c\ge0$ 单调不增且连续。在 $0\le c_1<c_2\le .272$ 上更有
\[
 0\le\log F_n(c_1)-\log F_n(c_2)\le 2(1-1/n)(c_2-c_1).
\]
因而在这一整段上，若能证明在稠密子集上逐点收敛，就能推出一致收敛。

证明。单调性由可行集嵌套得到。取任意 $c_2$ 系统，在每对的较小编号一端附加一个独立 Bernoulli 位，成功概率 $c_1/c_2$，只在相应位成功时保留该对禁配。所有新增位相互独立并与原值独立。所得系统满足 $c_1$ 预算。记避让概率从 $z$ 变为 $z'$。一次新增避让必有一对实际违反原禁配而该禁配被删除，且其余 $n-2$ 部在新系统中避让。因此
\[
 0\le z'-z\le \frac{c_2-c_1}{n}\sum_{i<j} Z'([n]-i-j).
\]
用 $Z'\le1$ 并取下确界得 $F_n(c_1)^n-F_n(c_2)^n\le(n-1)(c_2-c_1)/2$，足以证明连续性。若 $c_2\le .272$，两次调和界给 $2\sum_{i<j}Z'([n]-i-j)=\sum_i W'([n]-i)\le 2(n-1)W'([n])\le 4n(n-1)z'$。所以 $z\ge[1-2(n-1)(c_2-c_1)]z'$。对足够小的间距取下确界，将 $[c_1,c_2]$ 等分为 $m$ 段并相乘，令 $m\to\infty$ 后取对数并除以 $n$，即得推论。最后一句用稠密子集中的有限网和统一 Lipschitz 界得到一致柯西性。

极限存在、构造最优性、$.82$ 计数与 $.28$ 密度仍为 [open]。本证明没有确定完全图的精确临界密度，也不处理带高元禁盒的平方自由覆盖。
