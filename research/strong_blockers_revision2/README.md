# Minimum counts and stability for independent transversals under pairwise density bounds

英文研究稿 revision 2，2026-12-26。本包为 AI 辅助修订稿，未提交期刊，也未经过人类同行评议。独立会话的第二轮数学意见针对 revision 1。英文重写与证明重排需要另行核对。未指定署名、许可或投稿对象。

## 文件

- [英文全文](output/pdf/transversals.pdf) 与 [LaTeX 源文件](transversals.tex)。
- [第二轮意见与处理对照](RESPONSE.md) 标明每条结论的位置和需要再审的改写。
- [有限核查目录](checks/) 包含从 revision 1 原样复制的四个标准库 Python 程序及预期文本。运行 `python3 -B verify.py` 核对 SHA-256 并逐字节比较复跑输出。需要 Python 3.10+，勿使用 -O。
- 可用 Tectonic 0.17.0 编译。若已有相应 TeX 资源缓存，在包根运行 `mkdir -p build` 和 `tectonic --untrusted --only-cached --outdir build transversals.tex`。编译时间戳会影响 PDF 字节。清单校验的是随包发送的固定版本。

## 证据范围

上一轮审查给出 A、B、C、D、E1 和 E2 的条件蕴含 [proved]。本包中的有限核对仅为 [verified]。全类恢复比假设在 E2 区间仍为 [open]。文献比较为 [searched]，绝对优先权为 [open]。尚无三次幂最优性或对所有有限规模有效的非平凡误差估计。

研究目标是任意有限加权乘积空间逐对硬禁配的最少计数。它没有决定 Nagy 的临界密度、Buys–Kang–Ozeki 猜想、固定素数 7 的临界重复数或官方 Erdős–Selfridge 问题。
