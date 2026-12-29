# 大学物理（全一册）期末复习资料 — 编写规范

> 项目编号：01-008 | 制定日期：2026-12-25
> 本文件是各章编者的统一规范；与旧版 `physics_review/CONVENTIONS.md`、`01-002_physics-review-vol2/CONVENTIONS.md` 冲突时以本文件为准。

## 1. 范围与来源（用户 2026-12-25 确认）

1. **章范围**：第 1 至 11 章。第 12 至 15 章不收录。
2. **必须收录的内容**：
   - **教材例题**：旧版第 1–11 章资料中的全部教材例题（`\exa`）。
   - **课件例题**：任课教师课件正文中的全部「例」，以及「各章补充例题」中的全部题目。
   - **课件习题**：各章补充习题中的全部题目；课件正文中独立出现的课堂练习题同样收录。
   - **作业题**：旧版资料标注 `\hwtag` 的 41 道题，加上用户 2026-12-29 提供的 2026 年大学物理作业（第 1–14 次，共 42 题，其中 5-11、7-17、8-14、8-28、10-30 与旧版重复）中新增的 37 道，合计 78 道（第 1–11 章），全部收录并用 `\hwtag` 标注重点详解。
3. **不收录**：旧版一般教材课后习题（作业题除外）、各章思考题、第 12–15 章内容。
4. **去重与溯源**：同一题目在多个课件文件或教材中重复出现时只收录一次，题后括注全部出处（如「课件 1-1 例 2；补充例题 1」）。判断「同一题」以题干物理情境、已知量与所求量为准；仅改数字者视为不同题。

## 2. 目录约定

| 路径 | 用途 |
|---|---|
| `work/courseware_pdf/` | 课件转出的 PDF（按章分组，只读） |
| `work/courseware_md/` | MinerU OCR 得到的 Markdown 与图片（只读） |
| `work/homework_old/` | 旧版作业题抽取结果（`chXX_homework.tex`、`index.md`） |
| `work/inventory/` | 每章来源清单 `chXX.md`：逐题列出出处、题号、在成品中的位置或剔除理由 |
| `work/tex_sources/` | 从旧版抽出的教材例题与要点，供各章写作参考 |
| `latex/` | 成品 LaTeX：`main.tex`、`chapters/chXX.tex`、`style.sty`、`scipub.cls` |
| `scripts/` | 转换、OCR、抽取与校验脚本 |

## 3. 章名（第 1–11 章）

1. 质点运动学
2. 牛顿定律
3. 动量守恒定律和能量守恒定律
4. 刚体转动
5. 静电场
6. 静电场中的导体和电介质
7. 恒定磁场
8. 电磁感应\quad 电磁场
9. 振动
10. 波动
11. 光学

## 4. 章节结构

每章文件 `chapters/chXX.tex` 以 `\chapter{章名}` 开头，按知识点分节，顺序尽量与课件一致。每个知识点：

```latex
\section{知识点 N：……}
\begin{keypoints}
\begin{itemize}[leftmargin=1.5em,itemsep=1.5pt]
  \item ……
\end{itemize}
\end{keypoints}

\subsection*{教材例题}
\exa{1.1}（教材 §1-1 例 3）题目…… \sol ……

\subsection*{课件例题}
\exac{1.1}（课件 1-1 例 2）题目…… \sol ……

\subsection*{课件习题}
\xitic{课1-1}（课件补充习题第 1 题）题目…… \sol ……

\subsection*{作业题}
\xiti{1-19}\hwtag 题目…… \sol ……
```

- 某一类为空时省略对应 `\subsection*`。
- 知识点粒度：课件中各节标题的「一、二、三……」；相邻小点可合并，但每个知识点必须有 `keypoints` 框。
- 章内编号：
  - 教材例题：`\exa{X.1}`、`\exa{X.2}`…… 连续编号，沿用旧版顺序；
  - 课件例题：`\exac{X.1}`、`\exac{X.2}`…… 连续编号，同一题多出处时括注；
  - 课件习题：`\xitic{课X-1}`…… 按补充习题原编号；正文课堂练习按出现顺序编 `课X-S1`；
  - 作业题：沿用旧版教材编号 `\xiti{X-Y}\hwtag`。

## 5. 内容与写法

1. 每道题必须有题目、完整解答；解答包括思路、推导、数值代入与带单位的结论。选择题须写选项与理由；证明题须写出关键步骤。
2. 题目陈述忠实于来源，只修正 OCR 的明显错误（下标、上下标、符号、单位、断行、矢量粗体），不改题意。OCR 公式统一改为规范 LaTeX。
3. 教材例题与作业题可直接以旧版 `work/tex_sources/` 为底稿整理；课件题以 `work/courseware_md/` 为准，必须独立核对数值与符号。
4. 带编号公式一律写作 `\begin{equation*} ... \tag{1} \end{equation*}`；不能用 `\[ ... \tag{1} \]`。
5. 矢量用 `\boldsymbol{v}`（或 `\vec{v}`，章内统一），单位正体并用 `\mathrm{}`。
6. 插图：
   - 简单几何图、受力图、曲线图用 TikZ 重绘，几何关系、标注、方向必须正确；
   - 复杂或不规则的图允许使用 `work/courseware_md/` 中切出的图片，复制到 `latex/figures/chXX/` 后用 `\includegraphics` 插入，图宽不得超过 `\linewidth`；
   - 不用原课件中的公式截图代替公式，公式一律排成 LaTeX。
7. 版面为 B5，版心宽约 124mm；TikZ 图与图片宽度 ≤ `\linewidth`，编译日志中 >10pt 的 Overfull 须修正。

## 6. 来源清单与核对（硬性）

每章动笔前先生成 `work/inventory/chXX.md`，逐条列出：

- 来源文件（PPT/PPTX/PDF 名）；
- 原题编号或定位（页码/题号）；
- 处理结果：收录到 `chXX.tex` 的 `\exac{X.n}` / `\xitic{…}` / `\exa{X.n}` / `\xiti{…}`，或标注「重复（并入某题）」「无题目（纯知识点页）」；
- 可疑或缺图缺字的提醒。

章完成后统计三组数量并核对：课件例题数、课件习题数、作业题数（78 道按章分配）。`scripts/check_chapters.py` 负责检查作业题齐全与章文件基本格式。

## 7. 编译

在 `latex/` 目录用 XeLaTeX 编译两遍：

```bash
xelatex -interaction=nonstopmode -halt-on-error test_chXX.tex
xelatex -interaction=nonstopmode -halt-on-error test_chXX.tex
```

全册主文件为 `main.tex`。退出码为 0 且 log 中无 `! ` 开头错误行视为通过。

## 8. HTML 版本（用户 2026-12-25 确认）

- 与 LaTeX 同内容：全部知识点要点、教材例题、课件例题、课件习题、作业题与解答；不另写通俗讲解与详细讲解。
- 生成流程：`scripts/extract_tikz.py`（提取 TikZ 并渲染 PNG）→ `scripts/build_html.py`（Pandoc 转 HTML、`\exac`/`\xitic`/`\exa`/`\xiti` 分组、KaTeX 静态预渲染、导航/搜索/索引/折叠答案）。
- 宏支持：`\exa`→例、`\exac`→课件例、`\xiti`→习题、`\xitic`→课件题、`\hwtag`→作业题标记。
- 成品输出到 `大学物理（全一册）期末复习资料/大学物理（全一册）期末复习资料.html`。

## 9. 禁止事项

- 不得修改 `latex/scipub.cls`、`latex/slashbox.sty`、`work/courseware_pdf/`、`work/courseware_md/`、`work/homework_old/`。
- 不得更改 `style.sty` 中已有宏的语义；新增宏须在本文件记录。
- 不得删减课件例题、课件习题或作业题来压缩篇幅；如遇 OCR 缺字无法恢复，写入 `work/inventory/chXX.md` 的存疑条目并在汇报中列明。
