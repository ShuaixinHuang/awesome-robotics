# 推荐资源与维护清单

请将资源加入 README 中最相关的一个分类，提供项目名、作者、官方入口和具体用途。不要跨分类重复收录同一项目。版本、发布日期和性能结论应附官方来源；核查日期与项目发布日期分开记录。

项目名、作者和介绍都要填写。空白、`&nbsp;` 或只有 HTML 注释的单元格会触发检查。项目入口也要给出读者能看到的[链接文字](https://github.github.com/gfm/#links)，例如 `[源码](https://example.org)`。如果第三列写了 `见说明`，请在第四列加上带文字的链接。检查结果会标出行号和列号，待补全的行仍计入条目数。

新增条目后同步修改首页总数、分类导航计数和 CHANGELOG。保持每个分类的表格连续，并优先使用现有稳定导航锚点。检查脚本从以“项目名称”开头的表头识别资源表，项目名是否加粗不影响计数和查重。

从“本期精选”复制项目名时，请先搜索资源表。名称整格为[行内链接](https://github.github.com/gfm/#links)时，检查脚本按链接文字查重。整格或整个链接文字为[行内代码](https://github.github.com/gfm/#code-spans)时，按代码内容比较。例如，`**LeLab**`、`[LeLab](https://github.com/huggingface/leLab)` 和 `` `LeLab` `` 视为同名。重复提示会给出该行和首次收录的行号。

在首页 [资源导航](README.md#navigation) 下保持一张连续的三列表格。每个方向在第一列链接一次，第二列填写概览，第三列填写条目数。若一行以 `| 99 | 182 |` 结尾，且 99 位于第三列，GitHub 会隐藏第四列的 182。检查脚本会按可见的第三列核对计数，并检查首页标注的方向总数。

每张资源表的表头和紧接着的分隔行都要保留四列，例如 `| :--- | :--- | :---: | :--- |`。缺少分隔行或两行列数不一致时，[GitHub Markdown](https://github.github.com/gfm/#example-203) 无法将这段内容识别为表格。检查脚本会指出对应的表头行号。

增删机器人专题时，同步更新首页的专题数和“机器人项目”下的专题导航表。每个三级专题标题前设置一个显式锚点，在该表中链接一次。快速开始中的链接可重复使用这些锚点。

方向和专题导航都需要可见的链接文字。例如，`[自动驾驶](#driving)` 可以作为入口，`[](#driving)` 和 `[&nbsp;](#driving)` 都会被报告为缺少入口。GitHub 在[每个表格单元格内分别解析链接](https://github.github.com/gfm/#tables-extension-)。请把整个链接写在同一格里。

专题导航表的表头和分隔行列数要一致。GitHub 会[忽略超出表头列数的单元格](https://github.github.com/gfm/#example-204)，因此添加入口时可以另起一行。单元格中要显示竖线时请写成 `\|`，即使在行内代码中也要转义。

提交前运行：

```bash
python scripts/check_catalog.py
```

跨文档链接可以使用[相对 Markdown 路径](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#relative-links)。例如，文档目录中的页面可用 `../README.md` 或从仓库根目录起算的 `/README.md` 返回首页。目录名和文件名的大小写要与仓库一致。即使在 Windows 上能打开 `../readme.md`，检查脚本也会指出大小写差异，并在能唯一匹配时显示仓库路径。

请把[行内链接](https://github.github.com/gfm/#links)写在同一行。路径含空格时可用尖括号包住地址，例如 `[指南](<docs/Quick Start.md#intro> "入门")`。检查脚本会核对文件与锚点，忽略可选的链接标题。普通地址支持最多三层配对圆括号。括号不配对时可用反斜杠转义，或将地址放在尖括号内。

链接到具体段落时，请在目标标题前沿用项目的显式锚点写法，例如 `<a id="nav-guide"></a>`，再链接到该锚点。检查失败时会显示来源文件和行号。

同一份文档中的每个锚点 ID 只能定义一次，多个链接可以指向它。复制练习时，请为新标题选一个新 ID，并更新对应入口。检查脚本会同时指出重复定义和首次定义的行号。不同文档可以使用相同的 ID。

[HTML 注释](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#hiding-content-with-comments)里的链接和锚点对读者不可见。例如，第三列只有 `<!-- [官网](https://example.com) -->` 时，检查会提示缺少项目入口。表格内请把注释写在同一行。多行草稿请放在表格外的[独立注释块](https://github.github.com/gfm/#html-blocks)里，以 `<!--` 开头，以 `-->` 结束。

请在第三列“项目地址”填写官方入口，沿用 `[官网](https://example.com)` 这样的 HTTP 或 HTTPS 链接。如果入口需要结合介绍阅读，请在第三列写 `见说明`，并把链接放在第四列。图片和[行内代码](https://github.github.com/gfm/#code-spans)示例不能代替项目入口。

检查脚本会比较“项目地址”中的 GitHub 仓库根地址，忽略大小写、`.git` 后缀、查询参数和锚点。若两个名称指向同一仓库，请合并条目。单仓库中的独立子项目可以直接链接到各自的子目录。

该检查离线运行，不将请求失败或限流误报成资源失效。新工具、模型或硬件如果没有实际运行，请准确说明所核查的官方资料。

## 提交推荐或纠错

可以先 [提交 Issue](https://github.com/ShuaixinHuang/awesome-robotics/issues/new/choose)，也可以直接开 PR。提交前搜索现有条目与 PR。用一句话说明读者能用该资源做什么。有版本或许可信息时附官方地址，并说明核查的是文档、运行示例还是真机结果。

如果是在已有 PR 上继续修改，先同步上游 `main`，再按当前清单重新计算数量。可以用 `python -m unittest discover -s tests -v` 运行检查脚本的测试。
