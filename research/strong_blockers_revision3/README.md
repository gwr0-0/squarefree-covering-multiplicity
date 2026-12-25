# Minimum counts and stability for independent transversals under pairwise density bounds

这是 2026-12-26 的英文第三稿，按第二稿独立审查意见小修。研究和写作有 AI 辅助，未提交期刊，未经过人类同行评议。第三稿尚未单独复审。

## 阅读顺序

1. [英文论文](output/pdf/transversals.pdf) 共 17 页。第 1 节陈述精确指数率、稳定性与部分横截集下界。第 8 节单列附加假设下的推广。
2. [LaTeX 源码](transversals.tex) 含完整证明与参考文献。
3. [逐条回复](RESPONSE.md) 说明与第二稿的差别、审稿中需要澄清的范围及计算证据的限度。

## 结论的适用范围

- 对每个固定的 \(0<c\le 1/4\)，定理 1 和 2 在逐对禁配质量至多 \(c/n\) 的全部有限加权系统中确定最小指数率，并刻画接近该值的系统。三次幂是否最优、统一误差的有效速率仍为 [open]。
- 对每个固定的 \(0<c\le 1/2\)，定理 3 允许舍弃依系统而定的 \(o(n)\) 个整部。结论只涉及其余部的避让概率。
- 命题 4 的转变点只属于平衡构造族。命题 11 及第 8 节的进一步推论需要第 6.1 节的统一恢复假设。附录 B 所列外部稿件没有作为定理 1–3 的输入。
- 第二稿独立会话将上述范围内的书面证明及条件蕴含评为 [proved]。文献比较为 [searched]，绝对优先权仍为 [open]。本文没有决定 Nagy 临界密度猜想、Buys–Kang–Ozeki 猜想、固定素数 7 的平方自由覆盖问题或官方 Erdős–Selfridge 问题。

## 复现

在解包后的根目录运行下列命令。需要 Python 3.10 或更新版本，仅使用标准库，保留断言。

```sh
python3 -B verify.py
```

程序核验清单中的 13 个文件并复跑四份有限检查，逐字节对比预期输出。成功末行为 `FINITE CHECKS: PASS`。证据限于有限输入 [verified]。清单自身和额外文件不在程序核验范围内，传输时可另对照 ZIP 的 SHA-256。正文证明无需运行程序。

使用已备妥 TeX 资源的 Tectonic 0.17.0 可在另一个目录重编。编译时间戳会改变 PDF 字节。

```sh
mkdir -p build
tectonic --untrusted --only-cached --outdir build transversals.tex
```
