# 大素因子覆盖的中心化节省量上界 · 修订 1

[10 页论文](output/pdf/two_sided.pdf) · [LaTeX](two_sided.tex) · [审稿回复和复核勘误](RESPONSE.md) · [正文差异](revision.patch)

研究有限的整数同余覆盖，允许重叠。每个模数大于 1，所有素因子至少为素数 \(p\)。重复数按相同模数的出现次数计。\(R_{\rm all}(p)\) 为能实现覆盖的最小统一重复上限，\(R_{\rm sf}\) 限制模数平方自由，\(R_{\rm pair}\) 只用 \([p,2p]\) 的素数及两个不同此类素数的乘积。置
\[
 \lambda=p/\log p,\qquad D_R=(p-R)/\lambda-\log\log p.
\]

正文定理 1 [proved] 给出 \(\limsup D_{R_{\rm all}}\le\gamma-0.003\)。证明用带余项素数定理，数值检查不参与推理。原稿通过一次独立会话审查，建议小修。修订稿和新增附录尚未经过新的独立审查。没有期刊同行评审或仓库权威检查点的含义。

结合配套稿 *Multiplicity in covering systems with large prime factors* 修订 1 命题 2 的构造，三模型分别有
\[
 \gamma-1\le \liminf D_R\le\limsup D_R\le\gamma-0.003,\qquad
 0\le R_{\rm pair}-R_{\rm all}\le (0.997+o(1))\lambda.
\]
极限是否存在及三者是否相等仍为 [open]。没有得到实际起算素数，未决定 \(r^*_\infty(7)\)，与官方 Erdős–Selfridge 问题有别。

附录 A 的引理 4 将双向删除用于有限加权盒。它假设延拓量换测度不等式、成对负载上界和总预算条件。选取两个端点代价中较小的一端，利用乘积测度上的柯西不等式，可直接估计选择方向带来的代价。正文定理 1 不依赖这条新增引理。这里不主张得到完全图的最佳密度常数。

## 复现

在解压目录执行，使用 Python 3.11 以上标准库，保留断言。三项常数和有限测试均为 [verified]，不验证整个渐近证明。

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B constants.py
python3 -B deletion_checks.py
python3 -B revision_checks.py
~~~

与原稿完全相同的两个程序检查固定有理不等式和小系统的删除计数。新增程序检查指数矩上界、一个有正重叠且延拓比不达标的换测度实例、引理 4 的正下界实例以及 64 个非均匀二部关系。附带输出与程序同名，扩展名为 txt。审稿程序的差异文件只供有原审稿目录的读者复算，使用方法见回复。

PDF 由 Tectonic 0.17.0 离线编译。资源已缓存时可用以下命令。重新编译所得 PDF 的时间戳可能不同。

~~~sh
mkdir -p build
tectonic --untrusted --only-cached --outdir build two_sided.tex
~~~
