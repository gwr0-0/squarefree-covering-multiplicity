# 命题 3（定理 D）的补证稿 v2

> 修订说明：v2 根据主会话的 `.work/referee_followup/FINDINGS.md` 修正了 v1 的式 (24) 错误、依赖图措辞、求和范围与尾和首项。原 v1 保留不动；勿再使用 v1 的逐历史式 (24)。本稿结论与常数不变。

本文件只是审稿人的独立补写，不修改 `.work/horizon/review/REPORT.md`。它把原稿中三处需要明写的计数/归纳和量词次序补全；结论和常数不变。仍以自然对数为底。

设 \(p\) 为素数，\(L=\log\log p\)，\(Y=p^{1+2/L}\)。记 \(R_{\rm pow}(p)\) 为允许模数含任意素数幂时的统一重复次数界。以下先证：若一个有限覆盖的模数均满足 \(P^-(d)\ge p\)，且每个模数至多使用
\[
 r\le p-\frac{100p}{L} \tag{1}
\]
次，则对充分大的 \(p\) 不可能。这里 \(P^-(d)\) 表示最小素因子；条件不要求平方自由。

## 1. 构造方向

取
\[
 g=\left\lfloor\frac p{8\log p}\right\rfloor,\quad r=p-g,\quad
 h=\left\lfloor\frac{3p}{32\log^2p}\right\rfloor .
\]
由带经典非零自由区域余项的素数定理
\(\pi(x)=\operatorname{Li}(x)+O(xe^{-c\sqrt{\log x}})\)，
\[
 \pi(p+g)-\pi(p)=\left(\frac18+o(1)\right)\frac p{\log^2p}>h+1.
\]
取 \(h+1\) 个不同素数 \(u\in[p,p+g]\)。在模 \(u\) 的坐标上，用 \(r\) 个单素数类，剩余 \(q_u=u-r\) 满足
\[
 g\le q_u\le 2g.
\]
将 \(q_u\) 个剩余值分成 \(h\) 个颜色类，使每类至多 \(\lceil2g/h\rceil\) 个值。对每一对坐标 \(u,v\)，使用全部同色的值对作为模 \(uv\) 的类。每对坐标的类数至多
\[
 B\le h\left(\frac{2g}{h}+1\right)^2
 =\frac{4g^2}{h}+4g+h
 =\left(\frac23+o(1)\right)p<p-g=r. \tag{2}
\]
每个单素数模数用了 \(r\) 次，每个双素数模数用了至多 \(B\le r\) 次。任意百分数点若未被单素数类覆盖，就在每个坐标得到一个颜色；共有 \(h+1>h\) 个坐标，故有两坐标同色，该点属于对应双素数类。因此
\[
 R_{\rm pow}(p)\le R(p)\le p-g \quad\text{（大 }p\text{）}. \tag{3}
\]
特别地，构造本身是平方自由的；它给出 \(p-R(p)\ge g\)。

## 2. 条件 LLL 引理

使用如下标准形式（可由簇展开或通常的非对称 LLL 归纳得到；亦见 Haeupler--Saha--Srinivasan, arXiv:1001.1231 的 conditionally LLL 界）。若有限坏事件 \(E_i\) 满足
\[
 \Pr(E_i)\le x_i\prod_{j\sim i}(1-x_j),\qquad 0<x_i<1, \tag{4}
\]
其中 \(i\sim j\) 表示两个不同事件所依赖的坐标变量集合相交（即“支撑有交”）；不是只用“两两不独立”来定义依赖图，因为后者不保证与所有非邻居生成的联合事件族独立。则对任意事件 \(C\)，
\[
 \Pr\left(C\mathrel{\Big|}\bigcap_j\overline{E_j}\right)
 \le \Pr(C)\prod_{i:\,I_i\cap I_C\ne\varnothing}(1-x_i)^{-1}, \tag{5}
\]
其中 \(I_i,I_C\) 分别是一组使事件只依赖其变量的指标（要求相容的依赖图邻域）。系数 \(x_i\) 可以因事件而异。

（5）的关键是逆乘积包含所有与 \(C\) 的依赖集相交的 \(i\)，包括 \(E_i\) 与 \(C\) 条件相容时可能造成的增大。

## 3. 删除纯素数与早期 LLL

以下所有乘积与求和均只遍历**实际出现在所反设系统里的素数坐标** \(\mathcal P_{\rm sys}\)；需要做大范围解析估计时，再把这个有限坐标集嵌入不小于 \(p\) 的全部素数中作上界。所有 \(q_u=u-r\) 也只在 \(u\in\mathcal P_{\rm sys}\) 上取。

反设覆盖存在，且满足 (1)。取系统出现的所有素数 \(u\) 为坐标，\(a_u\) 为其在系统所有模数中出现的最大指数。先只看模恰为 \(u\)（指数 \(1\)）的类。它们在模 \(u\) 的 \(u\) 个值中至多占 \(r\) 个；选取恰
\[
 q_u=u-r
\]
个未被占用的值，并在坐标 \(u\) 保留这些值及其模 \(u^{a_u}\) 的全部高位。保留后的坐标为 \(S_u\)，独立均匀测度；令 \(q_u=u-r\)。以后只删去模恰为 \(u^1\) 的类；所有模 \(u^e\)（\(e\ge2\)）及任何含至少两个素数的模都保留为“坏事件”。这明确允许任意素数幂。

任一指定模 \(u^e\) 的余数类在 \(S_u\) 中的比例至多
\[
 \frac1{q_u u^{e-1}}. \tag{6}
\]
这也是精确的乘积空间柱界。

对支撑 \(I_H\)（含 \(u\) 表示 \(e_u\ge1\)）的早期类 \(H\)（所有素因子 \(\le Y\)），设
\[
 x_H=\prod_{u\in I_H}\frac2{q_u u^{e_u-1}},
 \qquad
 \alpha_u=\sum_{e\ge1}\frac2{q_u u^{e-1}}
 =\frac{2u}{q_u(u-1)}. \tag{7}
\]
由 (6)，
\[
 \Pr(E_H)\le\prod_{u\in I_H}\frac1{q_u u^{e_u-1}}
 =2^{-|I_H|}x_H. \tag{8}
\]

下面核对邻域权重和。这里仅作与 \(u\) 有关的和；一个完整模数的指数向量一经固定，至多有 \(r\) 个同余类。因此
\[
 \sum_{H:\,u\in I_H}x_H
 \le r\,\alpha_u\left(\prod_{\substack{w\le Y\\w\ne u,\ w\ {\rm prime}}}(1+\alpha_w)-1+\frac1u\right). \tag{9}
\]
其中乘积展开计数“还含至少一个其他坐标”的形状，末项 \(r\alpha_u/u\) 是纯 \(u\) 的指数 \(e\ge2\) 之和：
\[
 r\alpha_u\Bigl(\frac1u\Bigr)
 =r\sum_{e\ge2}\frac2{q_u u^{e-1}}
 =r\frac{2}{q_u(u-1)}. \tag{10}
\]
注意 \(r\) 只来自“每个完整模形状至多 \(r\) 个类”，没有按坐标重复乘。

先估计倒数和。对 \(p\le u\le2p\)，由 \(q_u\ge100p/L\) 和 Jurkat--Richert/Chebyshev 的素数计数粗界，
\[
 \sum_{p\le u\le2p}\frac1{q_u}=O\!\left(\frac L{\log p}\right).
\]
对 \(2p<u\le Y\)，\(r<p\)，故 \(q_u=u-r\ge u-p\ge u/2\)。由 Mertens 的二阶形式
\(\sum_{u\le x,\ u\ {\rm prime}}u^{-1}=\log\log x+C+O(1/\log x)\)，
\[
 \sum_{2p<u\le Y}\frac1{q_u}
 \le2\sum_{2p<u\le Y}\frac1u
 =2\log\left(1+\frac2L\right)+O\!\left(\frac1{\log p}\right).
\]
所以对充分大的 \(p\)，
\[
 \sum_{u\le Y}\frac1{q_u}\le\frac5L,\qquad
 \sum_{u\le Y}\alpha_u\le\frac{10+o(1)}L. \tag{11}
\]
于是
\(\prod_{w\ne u}(1+\alpha_w)-1\le e^{10/L+o(1/L)}-1\le12/L\)；
且 \(r/q_u\le p/(100p/L)=L/100\)、\(\alpha_u\le(2+o(1))/q_u\)。代入 (9)：
\[
 \sum_{H:\,u\in I_H}x_H
 \le \frac{(2+o(1))L}{100}\left(\frac{12}{L}+\frac1u\right)
 <\frac14 \tag{12}
\]
对所有充分大的 \(p\)、所有 \(u\le Y\) 一致成立。又因 \(q_u\ge100p/L\to\infty\)，每个 \(x_H<1/2\)（大 \(p\)）。于是对固定 \(u\)，
\[
 \prod_{H:\,u\in I_H}(1-x_H)
 \ge \exp\!\left(-2\sum_{H:\,u\in I_H}x_H\right)
 >e^{-1/2}>\frac12. \tag{13}
\]
任一 \(H\) 的邻居是那些与它共享至少一个坐标的事件。把 (13) 对 \(u\in I_H\) 相乘，重复因子只会使乘积更小，故
\[
 \prod_{J\sim H}(1-x_J)
 \ge\prod_{u\in I_H}\prod_{J:\,u\in I_J}(1-x_J)
 >2^{-|I_H|}. \tag{14}
\]
结合 (8) 得 (4)。非对称 LLL 给出早期事件的避开概率为正，且 (5) 对任一早期柱集 \(C\)（依赖坐标集 \(I\)）给出
\[
 \Pr(C\mid \text{避开早期事件})
 \le 2^{|I|}\prod_{u\in I}\frac1{q_u u^{e_u-1}}
 =\prod_{u\in I}\frac2{q_u u^{e_u-1}}. \tag{15}
\]
这里把 (5) 中的逆积按坐标拆分，再用 (13)：每个 \(u\in I\) 的逐坐标逆积不超过 \(2\)。

## 4. 逐坐标重采样后的柱界

下面处理 \(v>Y\)。在历史 \((X_w:w<v)\) 给定后，令 \(S_v\) 为“最大素因子为 \(v\)”的类的比例之和：
\[
 S_v=\sum_{\substack{C:\,\max P^+(m_C)=v}}
 \mathbf 1\{X_{<v}\text{ 与 }C\text{ 的较低坐标条件相容}\}
 \frac1{q_v v^{e_{C,v}-1}}. \tag{16}
\]
意义上，\(S_v\) 是禁止比例（并集比例）的上界。若 \(S_v\le1/2\)，在未被这些类禁止的值中均匀取样，本阶段命中的条件概率为 \(0\)。若 \(S_v>1/2\)，在整个保留的 \(v\)-坐标上均匀取样，本阶段命中概率至多 \(S_v\le 2^kS_v^k\)（任意 \(k\ge1\)）。故
\[
 \Pr(\text{阶段 }v\text{ 命中}\mid\text{历史})
 \le \mathbf 1_{\{S_v>1/2\}}S_v
 \le2^kS_v^k. \tag{17}
\]

这一步还须说明重采样后的测度仍有柱界 (15)。固定 \(v^e\) 的一个余数类，它在保留空间中的比例为至多 \(1/(q_vv^{e-1})\)。若用全空间均匀取样，条件比例就是此数；若在允许集中取样，允许集测度至少 \(1/2\)，所以任何固定柱在条件测度中的比例至多其两倍。因此当前坐标的任一 \(v^e\)-柱条件概率至多 \(2/(q_vv^{e-1})\)。对历史坐标用归纳假设（它们已有的乘积柱界不因下一样本的选取改变），可把逐坐标条件概率相乘，得到对所有截至 \(v\) 的柱集仍有 (15) 形的上界。没有使用、也不需要条件化后坐标独立。

## 5. 高阶矩的完整计数

令 \(k=\lfloor L\rfloor\)。固定历史，把 (16) 的 \(k\) 次方展开为有序 \(k\) 元组。先固定每个位置 \(i=1,\dots,k\) 的完整指数矩阵
\[
 (e_{i,u})_{e_{i,u}\ge0,\ u\le v}.
\]
对每个位置，完整模数 \(m_i=\prod_{u:\,e_{i,u}>0}u^{e_{i,u}}\) 至多有 \(r\) 个类，故在这个指数矩阵下，全部类元组至多有 \(r^k\) 个（这是全局的 \(r^k\)，不是逐坐标各乘 \(r\)）。

固定指数矩阵后，当前坐标 \(v\) 的因子为
\[
 \sum_{e_1,\dots,e_k\ge1}\prod_{i=1}^k\frac1{q_v v^{e_i-1}}
 =\left(\frac{v}{q_v(v-1)}\right)^k. \tag{18}
\]
对一个较早坐标 \(u<v\)，设 \(A=\max_i e_{i,u}\)。若所有带正指数的条件相容，其交等于其中最大指数 \(A\) 的柱集；由 (15)，其历史测度至多 \(2/(q_u u^{A-1})\)。若不相容则为 \(0\)。最大指数恰为 \(A\ge1\) 的指数向量数是
\[
 (A+1)^k-A^k. \tag{19}
\]
于是
\[
 \mathbb E S_v^k
 \le \left(\frac{rv}{q_v(v-1)}\right)^k
 \prod_{u<v}\left(1+\frac2{q_u}\sum_{A\ge1}
 \frac{(A+1)^k-A^k}{u^{A-1}}\right). \tag{20}
\]
其中 \(A=0\) 的向量贡献 \(1\)。再次强调：没有把不同坐标的模数类数重复乘；对固定完整指数矩阵，\(r^k\) 已全局计入。

因 \(A+1\le2^A\)，
\[
 \sum_{A\ge1}\frac{(A+1)^k-A^k}{u^{A-1}}
 \le\sum_{A\ge1}\frac{2^{Ak}}{u^{A-1}}
 =\frac{2^k}{1-2^k/u}\le2^{k+1} \tag{21}
\]
（大 \(p\) 时 \(2^k<u/2\)）。故 (20) 最后一个乘积的对数至多
\[
 2^{k+2}\sum_{u<v}\frac1{q_u}. \tag{22}
\]
对 \(p\le u<2p\) 与 \(2p<u<v\) 分段，前者贡献 \(O(L/\log p)\)，后者因 \(q_u\ge u/2\) 贡献
\(O(\log\log v)\)。所以
\[
 \log\left(\text{乘积}\right)
 =O\!\left((\log p)^{\log2}(1+\log\log v)\right), \tag{23}
\]
且该估计对 \(v>Y\) 一致给出乘积 \(\le v^{1/4}\)。确实，令 \(u_0=\log v\ge\log Y\sim\log p\)，则
\(\sup_{v\ge Y}\log\log v/\log v\le O(\log\log p/\log p)\)，而
\((\log p)^{\log2}\log\log p=o(\log p)\)。

## 6. 对无限尾部求和

记 \(H_v\) 为阶段 \(v\) 命中事件，\(\mathcal F_{<v}\) 为此前的坐标历史。**(17) 是逐历史的界；(20) 控制的是无条件矩 \(\mathbb E S_v^k\)，不能把二者合并成逐历史界。** 正确顺序是先对历史取期望，再用 (20)–(23)：
\[
 \Pr(H_v)
 =\mathbb E\bigl[\Pr(H_v\mid\mathcal F_{<v})\bigr]
 \le 2^k\mathbb E S_v^k
 \le 2^k\left(\frac{rv}{q_v(v-1)}\right)^k v^{1/4}
 \le \left(\frac{8p}{v}\right)^k v^{1/4}. \tag{24}
\]
最后一步同样用了 \(q_v=v-r\ge v/2\)（因 \(v>Y>2p\)）、\(v/(v-1)\le2\) 及 \(r\le p\)。这里没有声称每个历史都有这个界；无条件概率界正足以用于尾部的并集估计。

对充分大的 \(p\)，\(k\ge3\)，\(k-5/4>1\)。因此
\[
 \sum_{\substack{v>Y\\v\ {\rm prime}}}\left(\frac{8p}{v}\right)^k v^{1/4}
 \le (8p)^k\sum_{n>Y}n^{1/4-k}
 \le (8p)^k\left(Y^{1/4-k}+\frac{Y^{5/4-k}}{k-5/4}\right).
 \tag{25}
\]
积分端点不可缺少的 \(Y^{1/4-k}\) 首项在乘 \((8p)^k\) 后比第二项小一个 \(Y\) 因子，因此仍为 \(O(p^{-3/4+o(1)})\)。为核对主项，取 \(p\) 为底的对数。因 \(k=L+O(1)\)、\(\log Y=(1+2/L)\log p\)，
\[
 \frac{\log\left((8p)^kY^{5/4-k}\right)}{\log p}
 =k+(1+2/L)(5/4-k)+\frac{k\log8}{\log p}
 =-\frac34+O\!\left(\frac1L\right). \tag{26}
\]
所以 (25) 至多为 \(p^{-3/4+o(1)}<1/2\)（大 \(p\)）。把 (24) 对 \(v>Y\) 求和并取期望，全部末阶段命中概率之和小于 \(1/2\)；早期坏事件已以免为正的概率全部避开，故由并集界存在一条坐标路径不被任何类命中，与覆盖矛盾。

## 7. 阈值与两个端点

以上各步只需依次取充分大的 \(p\)：先使 \(L\) 足够大并满足 (12) 中的 \(0.24+o(1)<1/4\)、\(2^k<p/2\)；再使素数定理和 Mertens 的余项小于相应留出的常数；最后使 (25) 中的量小于 \(1/2\)。这些都是绝对常数，与系统包含的素数或模数形状无关。因此存在绝对 \(p_D\) 使得所有 \(p\ge p_D\) 均排除 (1)。

取反设 \(R(p)\le p-100p/L\)（\(R(p)\) 为整数，这个实数比较合法），可选 \(r=R(p)\)，矛盾。故
\[
 p-R(p)<\frac{100p}{\log\log p}. \tag{27}
\]
同一论证还排除 \(R_{\rm pow}(p)\le p-100p/L\)。与 (3) 合并：
\[
 \left\lfloor\frac p{8\log p}\right\rfloor\le p-R(p)
 <\frac{100p}{\log\log p},
\]
以及允许方幂的相应下界与上界。由此 \(R(p)/p\to1\)、\(p-R(p)\to\infty\)。

注意 (27) 的下界部分来自构造，指数平均值部分来自上界的排除；这两部分合起来才完成命题 3。仅由构造的 \(p-R(p)\ge g\to\infty\) 并不能推出 \(R(p)/p\to1\)，而 (27) 给出 \(R(p)\ge p-o(p)\)。
