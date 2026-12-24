# Prompt for a fresh session

Copy the text below into a new agent session opened in this repository:

---

你正在接手一个 squarefree box-covering 研究项目，工作目录是当前仓库。请先按顺序阅读 `START_HERE.md`、`STATUS.md`、`OPEN_PROBLEMS.md` 和 `RETRACTIONS.md`，然后运行 `python3 scripts/verify_core.py` 验证当前 checkpoint。不要把它误认为官方 Erdős–Selfridge / Erdős #7 问题的解。

当前核心状态是：`r*_infty(5)=3`，`4 <= r*_infty(7) <= 5`，并且 `r*_infty(p) >= 5` for `p >= 11`。请从 `OPEN_PROBLEMS.md` 选择一个具体任务继续，优先考虑决定 `r*_infty(7)` 是 4 还是 5，或寻找/排除一个显式 4-admissible cover。严格遵守证据标签；求解器状态、数值优化和采样都不能说成已证明；每次新发现先做独立或精确验证，再更新状态文档。不要重新尝试 `RETRACTIONS.md` 中列出的无效路线。未经用户明确同意不要 commit、push 或公开仓库。

---

The user's working language is Chinese; keep the final response and status updates in Chinese unless asked otherwise.
