# 完全图密度 Turán 问题的有向分割证明

原证明的独立审查对象是 SHA-256 以 eb055aa4 开头的原稿。这里保留原阈值和论证，补全有向分割与计费。较强的调和平均数证明见单独稿件，其证明不依赖本文。

## 命题

有 $n$ 个有限概率空间 $(V_i,\mu_i)$，每对不同部有禁配关系 $E_{ij}\subset V_i\times V_j$，$E_{ji}$ 为其转置。若
\[
  (\mu_i\otimes\mu_j)(E_{ij})\le \delta=c/n,\qquad c=13/50,
\]
则当 $n\ge 60000$ 时，可从每部各取一个值且不触犯任何禁配。这里的起点与部大小、原子权重和关系无关。

定义 $d_{\rm crit}(K_n)$ 为无横截系统的最小允许边密度的上确界，故有 $d_{\rm crit}(K_n)\le 1-13/(50n)$。Csikvári–Nagy 的一般界为 $d_{\rm crit}(H)<1-1/(4(\Delta(H)-1))$（此处只取 $\Delta\ge 2$），对 $K_n$ 的缺边系数趋于 $1/4$。此处只比较明确的文献界。等号处的存在性由本文直接证明，单由上确界的不等式未必能推出。

## 1. 最小失败集合

删去零概率原子。记 $Z(T)$ 为在 $T$ 中独立抽样且避开内部所有禁配的概率，$P_T$ 为条件成功分布，$Z(\varnothing)=1$。写
\[
 R_i(T)=Z(T)/Z(T-i),\qquad a=1/2 .
\]
若每个非空子集上每个比值都定义且至少为 $a$，则结论已成立。否则选一个包含极小的失败集合 $J$，其真子集均有正的 $Z$ 且所有相应比值至少为 $a$。选 $b\in J$ 使 $R_b(J)<a$，置 $S=J-b$。在真子集 $T$ 上，$P_T$ 的第 $i$ 个边际相对 $\mu_i$ 的密度至多 $1/R_i(T)$，因为分子是删去该部后，特定值可插入的概率，至多为 1。

对 $i\in S$，记 $R_i=R_i(S),\ w_i=a/R_i\le 1$，并置
\[
 s=|S|/n,\qquad W=\frac1n\sum_{i\in S}w_i .
\]
在 $b$ 处用并集界和上述边际界，
\[
 1-a<1-R_b(J)\le\sum_{i\in S}\delta/R_i=(c/a)W,
 \qquad W>25/26 .
\]

## 2. 每个方向的损失

以下 $i,j$ 都属于 $S$。对不同的 $i,j$，令 $h_i(x)$ 为 $P_{S-i}$ 下 $x$ 可插入 $i$ 的概率，$h_i^{-j}(x)$ 为在 $P_{S-i-j}$ 下的对应概率。写
\[
 \rho_{j|i}(y)=h_j^{-i}(y)/R_j(S-i)\le1/a ,
\]
这是 $P_{S-i}$ 在 $j$ 部的边际密度。用 $\pi_{ij}=\mu_i\otimes\mu_j$。将 $\delta/a$ 和实际期望阻挡量的差分成两部分
\[
 U_{ij}=(\delta-\pi_{ij}(E_{ij}))/a,\qquad
 D_{ij}(F)=\int_F(1/a-\rho_{j|i}(y))\,d\pi_{ij}(x,y)\quad(F\subseteq E_{ij}).
\]
两者均非负。对 $P_{S-i}$ 下的其余赋值和独立的 $x\sim\mu_i$，记阻挡 $x$ 的部数为 $N_i$，令 $O_i=\mathbb E (N_i-1)_+$。因 $\Pr(N_i\ge1)=1-R_i$，有恒等式
\[
 e_i:=R_i-1+(|S|-1)\delta/a
  =\sum_{j\ne i}(U_{ij}+D_{ij}(E_{ij}))+O_i .
\]
加权求和给出损失总额
\[
 \mathcal E=\frac1n\sum_i w_i e_i
 =as-(1-(s-1/n)c/a)W
 \le a-(1-c/a)W\le 1/26 . \tag{1}
\]

## 3. 给每条禁配选一个方向

记 $d_{ij}(x)=\mu_j\{y:(x,y)\in E_{ij}\}$。给指标固定全序。对每条 $(x,y)\in E_{ij}$，若 $(d_{ij}(x),i)$ 按字典序小于 $(d_{ji}(y),j)$，则把 $(x,y)$ 选入 $L_{i\to j}$。否则 $(y,x)$ 选入 $L_{j\to i}$。因此有不交分割
\[
 E_{ij}=L_{i\to j}\ \dot\cup\ L_{j\to i}^{\mathsf T}.
\]
这里 $\mathsf T$ 表示转置，所有平手都只取一次。每一无序对的代价有界，因为
\[
 \int_{E_{ij}}\min(d_{ij}(x),d_{ji}(y))\,d\pi_{ij}
 \le \sqrt{\pi_{ij}(E_{ij})\int_{V_i\times V_j}d_{ij}(x)d_{ji}(y)\,d\pi_{ij}}
 \le\delta^{3/2}.
\]
首步用 $\min(u,v)\le\sqrt{uv}$ 和柯西不等式，第二步中乘积积分等于 $\pi_{ij}(E_{ij})^2$。记
\[
 M=\frac1{na}\sum_{i<j} w_i w_j\delta
 =\frac{c}{2a}\left(W^2-\frac1{n^2}\sum_i w_i^2\right)
 \ge 25/104-c/n=:M_0 .
\]
这里 $M\le c/(2a)$。用实际边际构造
\[
 m_i(x)=\sum_{j\ne i} w_j\int {\bf1}_{L_{i\to j}}(x,y)\rho_{j|i}(y)\,d\mu_j(y),
 \qquad f_i(x)=\min\{m_i(x),1-h_i(x)\}.
\]
置 $d\nu|_{V_i}=(w_i/n)d\mu_i$，在不交并上分别写 $f,h$，并记
\[
 A=\int f\,d\nu,\qquad B=\int f(1-h)\,d\nu,\qquad Q=\int h\,d\nu=as\le a .
\]
显然 $0\le A\le M$。下面证明
\[
                    M-A+aB\le \mathcal E+c\sqrt{c/n}. \tag{2}
\]

**正向差额。** 从 $M$ 换为选中禁配的加权质量，未用预算的代价为 $\sum_{i<j}w_iw_j U_{ij}/n$。把密度 $1/a$ 换成 $\rho_{j|i}$ 再损失 $\sum_{i\ne j}w_iw_jD_{ij}(L_{i\to j})/n$。最后从 $m_i$ 截到 $f_i$，在每个 $x$ 处至多损失给定 $x$ 的条件期望 $\mathbb E[(N_i-1)_+\mid x]$，因为 $m_i(x)$ 至多为全部阻挡的条件期望，而 $1-h_i(x)$ 是至少一次阻挡的条件概率。积分后总计至多 $\sum_i w_i O_i/n$。上述各项合计控制 $M-A$。

**反向差额。** 对 $(x,y)\in L_{i\to j}$，恢复 $j$ 后，直接由 $j$ 造成的阻挡概率至多 $d_{ij}(x)/a$。$P_{S-i}$ 在 $S-i-j$ 上的投影相对 $P_{S-i-j}$ 的密度是可插入的 $j$ 部测度除以 $R_j(S-i)$，至多为 $1/a$。故旧阻挡的概率至多为 $(1-h_i^{-j}(x))/a$。于是
\[
 a(1-h_i(x))\le d_{ij}(x)+1-h_i^{-j}(x).
\]
利用 $f_i\le m_i$、$\rho_{j|i}\le 1/a$ 和
$(1-h_i^{-j}(x))/a\le1/a-\rho_{i|j}(x)$，得
\[
 aB\le\frac{\binom n2}{na}\delta^{3/2}+\frac1n\sum_{i\ne j}w_iw_j D_{ji}(L_{i\to j}^{\mathsf T}).
\]
首项使用本节开头的积分估计对无序对求和，且至多为 $c\sqrt{c/n}$。交换反向和中的两个哑指标后，对固定有序对 $(i,j)$，两次使用的正是
\[
 \frac{w_iw_j}{n}\left(D_{ij}(L_{i\to j})+D_{ij}(L_{j\to i}^{\mathsf T})\right)
 =\frac{w_iw_j}{n}D_{ij}(E_{ij}).
\]
按第 2 节恒等式，总额为
\[
 \mathcal E=\frac1n\sum_{i\ne j}w_i
 \big[U_{ij}+D_{ij}(E_{ij})\big]+\frac1n\sum_iw_iO_i.
\]
上式中每项 $D$ 只有一个权重 $w_i$。因 $w_iw_j\le w_i$，两项互补的支出合计不超过相应项。每个 $U$ 在正向只按 $i<j$ 计一次，也由对应有序项控制。截断只使用一次 $w_i O_i/n$。相加得到 (2)。

## 4. 矛盾

因为 $0\le f\le1-h$，有 $f/(1-h)\le f+h$，在 $h=1$ 时规定左端为 0。柯西不等式给出
\[
 A^2\le B\int \frac{f}{1-h}\,d\nu\le B(A+Q)\le B(A+a).
\]
设 $F(x)=x^2/(x+a)$。在 $x\ge0$ 上有 $0\le F'(x)\le1$。从 $A\le M$、$0<a<1$ 得
\[
 M-A+aB\ge M-A+aF(A)\ge aF(M)
 \ge aF(M_0).
\]
在 $n=60000$ 处，
\[
aF(M_0)-1/26=\frac{1262963278561}{2252236818000000}
> \frac{56}{10^5}>\frac{55}{10^5}> c\sqrt{c/n}.
\]
最后一步可将两边平方。左端随 $n$ 增大不减，右端递减，与 (1)、(2) 矛盾。证毕。

## 5. 文献比较与范围

记 $C_n=n(1-d_{\rm crit}(K_n))$。[Csikvári–Nagy 推论 4.5](https://arxiv.org/abs/1407.7873) 给出 $C_n\ge n/\tau_n^2$，其中 $\tau_n$ 是完全图匹配多项式的最大零点。递推 $P_n=XP_{n-1}-(n-1)P_{n-2}$ 对应副对角元 $\sqrt 1,\ldots,\sqrt{n-1}$ 的零对角三对角对称矩阵。最大行和给 $\tau_n\le2\sqrt n$，取最后 $h=\lfloor\sqrt n\rfloor$ 个分量为 1、其他为 0 的向量，Rayleigh 商至少为 $2(1-1/h)\sqrt{n-h}$。故该下界趋于 $1/4$。

[Nagy 构造 5.1](https://doi.org/10.37236/533) 给 $C_n\le n\eta_n$，其中 $\eta_2=1$ 且 $\eta_n=\eta_{n-1}(1-\eta_n)^2$。具体做法是加一个单点部，在每个旧部增加质量 $\eta_n$ 的新值与该单点相禁配，原值的质量同时乘以 $1-\eta_n$。两部从互禁单点开始。各对禁配质量相同，任何横截都须避开所有新值，故始终无解。由 $1/\eta_n-1/\eta_{n-1}=2-\eta_n$ 先得 $\eta_n=O(1/n)$，继而 $1/\eta_n=2n+O(\log n)$，从而 $\sum_{j=3}^n\eta_j=\tfrac12\log n+O(1)$。再次求和取倒数得 $n\eta_n=1/2+(\log n)/(8n)+O(1/n)$。最优性为其猜想 5.2。

所以这两条经典比较给出的渐近窗口为 $[1/4,1/2]$，前四节把左端改到 $13/50$。本文没有证明极限存在。[Wang 定理 1、2](https://arxiv.org/abs/2612.23464) 分别涉及完全二部图与一类星分解反例，不能直接代入 $K_n$。对指定公开材料的查新属于 [searched]，不主张绝对优先权。

这里的前提逐对限制禁配，允许任意原子权重。算术覆盖中的成对预算依素数变化，且可能有高元盒，以上结论不能直接收窄算术问题中的常数窗口。
