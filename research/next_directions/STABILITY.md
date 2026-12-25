# 同时具有低延拓比的部数与完全图禁配密度

研究草稿。本文给出完整书面推导 [proved]，常数可由 constants.py 以有理数复核 [verified]。本稿及所引用的 harmonic_followup 新增内容尚待独立审查。未纳入仓库检查点，未作新一轮优先权检索。

**命题。** 在 $n\ge2$ 个有限概率空间 $(V_i,\mu_i)$ 的独立乘积上，每一对部有一项禁配 $E_{ij}$，取 $E_{ji}=E_{ij}^{\mathsf T}$。若各对禁配的原始乘积概率至多为 $\delta=c/n$，其中
\[
 c=0.27185=\frac{5437}{20000},
\]
则每个子集 $S$ 上的避让概率 $Z(S)$ 均满足
\[
 Z(S)\ge (163/200)^{|S|},\qquad W(S):=\sum_{i\in S}Z(S-i)\le 2.008\, |S| Z(S).
\]
特别地，$d_{\rm crit}(K_n)\le 1-c/n$。本稿的目标是检验能否越过单凭局部标量闭合条件得到的 $c_*=0.271849169797\ldots$。计数结论在末节调用 ../harmonic_followup/PROOF.md 第 1 至 3 节，存在性和调和估计在此独立证明。

## 1. 概率记号和原有估计

设 $B=2.008$，$a=1-Bc=0.4541252$，$r=0.354$，$k=ar(2-r)$，
$A(t)=(k-at)_+$，$g(t)=1-A(t)$。所有有限小数均取精确值。目标是同时归纳
\[
 R_i(S)=Z(S)/Z(S-i)\ge a,\qquad W(S)\le B |S| Z(S).
\]
$Z(\varnothing)=1$，单点时显然。若有失败，取包含极小失败集 $S$，记 $m=|S|\ge2$。所有真子集均有正避让概率。对每个 $i$，用并集界再用真子集归纳得到
\[
 Z(S-i)-Z(S)\le\delta W(S-i)\le B(m-1)\delta Z(S-i).
\]
首步按插入 $i$ 的失败对 $ij$ 求和，对每一项删除除该对外一切碰到 $i,j$ 的限制。于是 $Z(S)>0$，$R_i(S)\ge a$，只能有 $W(S)>Bm Z(S)$。

下面的记号适用于任意非空 $L\subseteq S$，在每次使用时以 $L$ 为当前集合。记 $z_i=Z(L-i)$，$z_{ij}=Z(L-i-j)$，$P_J$ 为条件于避让成功的乘积抽样律。对 $x\in V_i$ 记 $t_i(x)$ 为在 $P_{L-i}$ 下 $x$ 的受阻概率，$u_i^j(x)$ 为在 $P_{L-i-j}$ 下 $x$ 可插入的概率。记 $d_{ij}(x)=\mu_j\{y:(x,y)\in E_{ij}\}$，$\pi_{ij}=\mu_i\otimes\mu_j$。对 $(x,y)\in E_{ij}$ 简写
\[
 t=t_i(x),\quad s=t_j(y),\quad u=u_i^j(x),\quad v=u_j^i(y),
 \quad d=d_{ij}(x),\quad e=d_{ji}(y),\quad \rho=z_i/z_{ij}=R_j(L-i).
\]
恢复 $j$ 并条件于插入成功，恰好得到 $P_{L-i}$。故
\[
 at\le \rho t\le 1-u+d.
 \tag{1}
\]
最后用到 $x$ 已在 $L-i-j$ 上受阻或撞上新值的并集界。交换 $i,j$ 同样有 $as\le1-v+e$。对任意子关系 $F_{ij}\subseteq E_{ij}$ 和非负函数 $f$，有
\[
 z_i\int f(x) P_{L-i}((x,X_j)\in F_{ij})\,d\mu_i(x)
 =z_{ij}\int_{F_{ij}} f(x)v\,d\pi_{ij}. \tag{2}
\]
这是先抽取 $L-i-j$ 上的避让赋值再检查 $y$ 可否插入所得的恒等式。另有
$\int_{E_{ij}}de\,d\pi_{ij}\le\delta^2$，因为将积分域放大到整个乘积空间后两个因子分离。

## 2. 一个真子集内不能同时有太多低延拓比

固定非空真子集 $L\subsetneq S$，置 $\eta=0.0005$，
\[
 H=\{j\in L:R_j(L)\le a+\eta\},\quad h=|H|,\quad
 W_H=\sum_{j\in H}z_j,\quad
 X=\delta\sum_{\{i,j\}\subseteq H} z_{ij}/W_H .
\]
仅在 $h>0$ 时定义 $X$。将证明
\[
 a(X-\eta)_+^2\le \eta+\sqrt\delta\,X. \tag{3}
\]

对固定 $x\in V_i$，用 $p_i^{\rm all}(x)$ 表示在 $P_{L-i}$ 下阻挡 $x$ 的部数的期望。由并集界 $p_i^{\rm all}\ge t_i$。定义
\[
 O_i=z_i\int(p_i^{\rm all}-t_i)d\mu_i,\qquad
 D_{ij}=z_{ij}\left(\delta-\int_{E_{ij}}v\,d\pi_{ij}\right).
\]
这两个量都非负。对 $i\in H$，由 (2) 和 $\int t_i=1-R_i(L)$ 有
\[
 O_i+\sum_{j\in L-i}D_{ij}
 =\delta W(L-i)-z_i(1-R_i(L))\le z_i(R_i(L)-a)\le\eta z_i. \tag{4}
\]
用到 $W(L-i)\le B(|L|-1)z_i$。若 $L$ 为单点，约定 $W(\varnothing)=0$。

将 $H$ 内每对的每个禁配点定向到一个有序对 $i\to j$，使起点的 $d\le e$，平手按固定次序。记选得的子关系为 $F_{ij}$，故 $F_{ij}\dot\cup F_{ji}^{\mathsf T}=E_{ij}$。以 $p_i$ 表示仅计算从 $i$ 出发的这些阻挡的期望次数，$q_i$ 为至少一次这种阻挡的概率。则
\[
 0\le q_i\le t_i,\qquad q_i\le p_i,\qquad p_i-q_i\le p_i^{\rm all}-t_i .
\]
末式是因为对一组事件的实际发生次数 $N$，重复计数为 $(N-1)_+$。由 (2)，将每个有序积分中的 $v$ 换成 1 所需的增量是 $z_{ij}\int_{F_{ij}}(1-v)$；每对实际质量与 $\delta$ 的差额只需补一次。两项合计不超过对应的 $D_{ij}+D_{ji}$。再扣除 $O_i$ 的损失，由 (4) 得
\[
 \sum_{i\in H}z_i\int q_i\,d\mu_i\ge W_H(X-\eta).
\]
因 $t_i p_i\ge q_i^2$，柯西给
\[
 \sum_{i\in H} z_i\int t_i p_i\,d\mu_i\ge W_H(X-\eta)_+^2.
\]
反向估计时，先用 (2)，再用 (1) 和 $v\le1$，得到
\[
 a\sum_{i\in H}z_i\int t_i p_i\,d\mu_i
 \le\sum_{i\ne j\in H} z_{ij}\int_{F_{ij}}(1-u+d)\,d\pi_{ij}.
\]
其中 $1-u$ 部分按反向的 $D_{ji}$ 支付，总计至多 $\eta W_H$。另一部分对每个无序对仅支付一次，积分至多
$\int_{E_{ij}}\min(d,e)\le\int_{E_{ij}}\sqrt{de}\le\delta^{3/2}$。所以右侧至多 $W_H(\eta+\sqrt\delta X)$，证明 (3)。两次使用 (4) 分别给同一个量的下、上界，各自的损失已经计入 (3)。

## 3. 极小失败集的总余量

以下取 $L=S$，所有 $z_i,z_{ij},t_i,u_i^j$ 均相对于 $S$ 重新定义。记 $W=W(S)$。定义非负余量
\[
 \sigma(t)=tg(t)-t+ar^2(1-t),\qquad
 G=2-k+de/k-g(t)v-g(s)u .
\]
第一项在 $at<k$ 时等于 $a(t-r)^2$，其余时等于 $ar^2(1-t)$。第二项的非负性可直接证明。置 $U=1-u,V=1-v$，则
$2-g(t)v-g(s)u=U+V+(1-V)A(t)+(1-U)A(s)$。此式逐变量不减，且 $U+A(t)\ge p=(k-d)_+$，$V+A(s)\ge q=(k-e)_+$。将两组的和分别降至 $p,q$ 后，表达式至少为 $p+q-pq$，因为交叉减项之和不超过两组的乘积。又
$p+q-pq=k-\min(k,d)\min(k,e)/k+(1-k)pq/k\ge k-de/k$。

记
\[
 M=\frac1W\sum_i z_i\int\sigma(t_i)d\mu_i,\qquad
 N=\frac1W\sum_{i<j}z_{ij}\int_{E_{ij}}G\,d\pi_{ij}.
\]
将 $T=\sum_i z_i\int g(t_i)t_i$ 展开，再由 (2) 对全部阻挡求和，得
\[
 W-(1+ar^2)mZ(S)+WM=T
 \le ((2-k)\delta+\delta^2/k)\sum_{i<j}z_{ij}-WN.
\]
由 $2\sum z_{ij}=\sum_i W(S-i)\le B(m-1)W$ 得
\[
 M+N\le (1+ar^2)\frac{mZ(S)}W-1+\frac{Bc}2(2-k)-\frac{b}{n},
 \qquad b=\frac{Bc}{2}(2-k-c/k).
\]
这里使用 $m\le n$ 并丢掉一个非正的 $-Bc^2/(2kn^2)$。因此
\[
 \frac{mZ(S)}W\ge\frac{1-Bc(2-k)/2}{1+ar^2}>0.497,\qquad
 M+N<D-b/n,\quad D=\frac{1+ar^2}{B}-1+\frac{Bc}2(2-k).
 \tag{5}
\]
代入可得 $0<D<0.00000161$，$b>0.193$。极小失败必须满足
$0<\delta<cD/b<0.00000227=:\delta_0$。这一步保留了有限规模余量。

由 (3)，在每个非空真子集的非空低比集合中必有 $X<0.036$。事实上在 $X=0.036$ 时 $0.454(X-\eta)^2>\eta+0.00151X$ 且其后两边之差递增，而 $a>0.454,\sqrt\delta<0.00151$。由 $z_{ij}\ge\max(z_i,z_j)$ 得 $2X\ge(h-1)\delta$。所以对每个 $i\in S$，在 $L=S-i$ 内取 $H_i=\{j:R_j(S-i)\le a+\eta\}$，有
\[
 \delta\sum_{j\in H_i}\frac1{R_j(S-i)}
 \le |H_i|\delta/a < (0.072+\delta_0)/0.454 <0.159 . \tag{6}
\]
空的 $H_i$ 直接满足 (6)。

## 4. 首次阻挡必须来自哪些部

设区间 $I=[0.334,0.374]$。在区间外 $\sigma(t)\ge a(0.02)^2(1-t)$。记
\[
 J=\frac1W\sum_i z_i\int_{t_i\in I} t_i\,d\mu_i .
\]
由 $\sum_i z_i\int(1-t_i)=mZ(S)$ 及 (5) 得
\[
 J\ge\frac{0.334}{1-0.334}\left(\frac{mZ(S)}{W}-\frac{M}{a(0.02)^2}\right)>0.244. \tag{7}
\]
将 $J$ 按可能的阻挡者用并集界从上估计。对 $j\in H_i$，由 (2) 及 $v\le1$，即使去掉区间限制，总贡献由 (6) 控制在 $0.159$ 以下。

对 $j\notin H_i$，$j\ne i$ 且 $t\in I$，置 $\lambda=0.334\eta=0.000167$，$A_0=0.094$。由 (1) 及 $A(t)=k-at\ge A_0$ 有
\[
 G\ge (1-u)+A(t)-k\ge\lambda-d,\qquad
 G\ge (1-v)+A(s)+v A(t)-k\ge v A_0-e .
\]
首个不等式用 $2-g(t)v-g(s)u=(1-u)+A(t)+(1-v)g(t)+u A(s)$。由 $G\ge0$ 即得
\[
 \lambda v\le G+\min(d,\lambda)v
 \le (1+\lambda/A_0)G+de/A_0. \tag{8}
\]
将 (8) 按 (2) 积分并求和。每个无序对最多计算两个方向，故这部分对 $J$ 的上界为
\[
 \frac{2(1+\lambda/A_0)N + Bc\delta/A_0}{\lambda}
 < 0.079.
\]
确切地，由 (5)，将 $N$ 换成 $D-b\delta/c$ 后分子为 $\delta$ 的仿射函数。检查 $0$ 和 $cD/b$ 两个端点即可，分别有
$2(1+\lambda/A_0)D<0.079\lambda$ 和 $Bc\delta_0/A_0<0.079\lambda$。后一端点处 $N$ 的上界为零。若将 $N$ 与 $\delta$ 各自独立取最大值，会丢失这一界。

综上 $J<0.159+0.079=0.238$，与 (7) 矛盾。故调和归纳成立，对所有有限 $n$ 都有正避让概率。这里的增益来自同一真子集内所有低延拓比位置必须共同满足 (3)，超出先前纯标量闭合条件。

## 5. 保留计数结论

引用 ../harmonic_followup/PROOF.md 第 1 至 3 节的参数曲线与积分上界 $I<0.204473$，并记其最优系数为 $c_*$。以概率 $1-t$ 独立地给每一部选择与所有值相容的空值，记新概率为 $Z_t(S)$。在对角线上按各激活参数求导得
$t Z'_t(S)=|S|Z_t(S)-W_t(S)$。每对禁配质量至多 $t^2c/n$。对 $0<t\le t_0=\sqrt{c_*/c}$，用旧稿的曲线，变元为 $t/t_0$，其对 $-\log Z_1(S)/|S|$ 的贡献至多 $I$。对 $t_0\le t\le1$，用本文已证调和上界 $B$。因此非空 $S$ 上
\[
 -\frac{\log Z(S)}{|S|}\le I+\frac{B-1}{2}\log(c/c_*)
 <0.204473+0.000002<\log(200/163).
\]
用 $\log x\le x-1$ 和 $c_*>0.271849$ 即可核实中间一步。空集结论直接成立。计数依赖旧稿的积分推导，存在性部分不依赖它。
