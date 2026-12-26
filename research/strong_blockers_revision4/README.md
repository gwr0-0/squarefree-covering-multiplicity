# Minimum counts and stability for independent transversals under pairwise density bounds

英文第四稿，2026-12-26。依据第三稿独立 AI 辅助审查意见小修。第四稿尚未单独复审，未提交期刊，未经过人类同行评议。研究和写作有 AI 辅助。

## 阅读

- [论文 PDF](output/pdf/transversals.pdf) 共 17 页。[LaTeX 源码](transversals.tex) 包含全部证明。
- [逐项回复](RESPONSE.md) 给出第三稿版本、修改位置、审稿辅助测试的限制与补查结果。

## 范围

- 仅假设每对部的禁配质量至多为 \(c/n\)。对固定 \(0<c\le1/4\)，定理 1、2 确定最小避让概率的指数率，并以到平衡标签系统的距离刻画近极值序列。下界的三次幂是否最佳、统一误差的有效速率仍为 [open]。
- 定理 3 在固定 \(0<c\le1/2\) 时允许舍弃依系统而定的 \(o(n)\) 个整部。端点的全填问题仍为 [open]。
- 命题 4 的转变点只描述平衡族。命题 11 和第 8 节的推广以第 6.1 节的全类、全子集统一恢复为前提。附录 B 讨论另引外部笔记时的适用范围。
- 第三稿独立审查将上述解析证明及带条件的蕴含评为 [proved]。已有公开资料的比较为 [searched]，绝对优先权仍为 [open]。随机映射的一般双随机矩阵推广另行处理。本文没有决定 Nagy 临界密度猜想、固定素数 7 的平方自由覆盖问题或官方 Erdős–Selfridge 问题。

## 复现

使用 Python 3.10 或更新版本和标准库，解包后在根目录执行以下命令，保留断言。

```sh
python3 -B verify.py
```

程序检查清单列出的 13 个文件，复跑四个有限检查并逐字节比对预期输出。末行应为 `FINITE CHECKS: PASS`。有限检查只标 [verified]。清单自身和额外文件不在程序核验范围内。论文证明不依赖这些计算。

如已缓存 TeX 资源，可用 Tectonic 0.17.0 在单独目录重编。编译时间戳会影响 PDF 字节。

```sh
mkdir -p build
tectonic --untrusted --only-cached --outdir build transversals.tex
```
