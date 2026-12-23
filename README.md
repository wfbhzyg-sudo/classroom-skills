# Classroom Skills

**一个 Codex 插件，10 个中文教学技能，10 个离线互动示例。** 适合想做互动课件、整理题库、复核作业或设计教学产品的老师和开发者。

**[下载完整插件包 v1.2.0](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/classroom-skills-v1.2.0.zip)**　·　[查看发布说明](https://github.com/wfbhzyg-sudo/classroom-skills/releases/tag/v1.2.0)　·　[使用许可](LICENSE)

**仅限非商业使用。** 允许免费使用、修改和分享。转发时保留版权声明、附上 [LICENSE](LICENSE) 全文，修改版须注明改动。禁止用于转售、付费培训、商业产品及其他商业用途，除非事先另获书面授权。正常领取教师工资本身不构成商业使用。

解压后双击 [demo.html](demo.html)，用右上角菜单、方向按钮或技能目录切换示例。无需账号或网络。下方截图均来自这份演示，题目和记录全部虚构。

### 01　互动课件 · 短缺量和成交量为什么刚好相同？

把价格上限从 20 元调到 25 元。短缺量由 30 变成 15 件，最多成交量却从 30 增至 35 件。让学生指认图上分别对应的距离和横坐标。

![互动课件演示，短缺量和成交量为什么刚好相同？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/slides.png)

## 安装 Codex 插件

适用于带有 `codex plugin` 命令的 Codex CLI。此插件通过 GitHub 仓库分发。安装时不需要学校账号、API 密钥或额外服务。安装后请开启新会话。

**从 GitHub 安装固定版本**。在终端依次执行以下两行。

```sh
codex plugin marketplace add wfbhzyg-sudo/classroom-skills --ref v1.2.0
codex plugin add classroom-skills@classroom-tools
```

**从 ZIP 安装**。如果不方便直接从 GitHub 安装，下载并解压完整包。在同时包含 `plugin.json` 和 `.agents/` 的目录打开终端，执行下列命令。请保留解压目录供本地插件源使用。两种安装方式选一种即可。

```sh
codex plugin marketplace add .
codex plugin add classroom-skills@classroom-tools
```

用 `codex plugin list --marketplace classroom-tools --json` 检查安装结果。插件名为 `classroom-skills`，插件源名为 `classroom-tools`。要了解仓库插件源如何工作，可查看 [OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins)。

### 在新会话里试用

直接描述任务，或输入以下带插件前缀的完整技能名。打开离线演示的「技能目录」还可切换调用方式，查看其余九个示例。

> 请用 $classroom-skills:classroom-slides 设计 5 分钟的价格上限实验。需求量为 100 − 2P，供给量为 10 + P。先让学生预测，再比较上限 20、25、30 和 40 元时的结果。给我一份可离线打开的互动 HTML。

### 只安装个别技能

如果仅需单项技能，把 `skills` 里相应的目录完整复制到项目的 `.agents/skills/`，例如 `.agents/skills/classroom-slides/SKILL.md`。单独安装时使用 `$classroom-slides`，无需插件前缀。已有独立技能的用户可以继续使用，避免重复安装。详见 [Codex 技能指南](https://developers.openai.com/codex/skills/)。

保留项目已有的协作规则，可按需参考 [AGENTS.md](AGENTS.md)。单独分享技能时，请随附 [LICENSE](LICENSE)。

### 移除插件

如需卸载，先移除插件。确认不再需要这个插件源后，可执行第二行移除源。这些命令不负责删除手动复制的单项技能。

```sh
codex plugin remove classroom-skills@classroom-tools
codex plugin marketplace remove classroom-tools
```

## 技能和示例索引

| 示例 | 技能说明 | 离线演示中可以尝试 |
| --- | --- | --- |
| 01 互动课件 | [classroom-slides](skills/classroom-slides/SKILL.md) | 拖动价格线、隐藏读数 |
| 02 登分核对 | [classroom-gradebook](skills/classroom-gradebook/SKILL.md) | 比对分数与备注 |
| 03 题库复核 | [classroom-questions](skills/classroom-questions/SKILL.md) | 核验换序题的答案 |
| 04 课堂投屏 | [classroom-projection](skills/classroom-projection/SKILL.md) | 私下预览与同步放映 |
| 05 组卷模考 | [classroom-assessments](skills/classroom-assessments/SKILL.md) | 剔除重复和待核题 |
| 06 批阅订正 | [classroom-feedback](skills/classroom-feedback/SKILL.md) | 对照两次作答与逐项反馈 |
| 07 学情报告 | [classroom-reports](skills/classroom-reports/SKILL.md) | 切换统计口径 |
| 08 课程权限 | [classroom-access](skills/classroom-access/SKILL.md) | 核对不同身份的资料权限 |
| 09 界面设计 | [classroom-ui](skills/classroom-ui/SKILL.md) | 实测切换课程后的布局位移 |
| 10 交互设计 | [classroom-interaction](skills/classroom-interaction/SKILL.md) | 多人申请、独立撤销 |

### 02　登分核对 · 分数没变，备注变了吗？

保留三位小数，区分空白和零。点击「模拟备注一致」，核对异常格数是否从 1 变成 0。

![登分核对演示，分数没变，备注变了吗？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/gradebook.png)

### 03　题库复核 · 两份卷子交换选项后还选 B 吗？

隐藏验算，先算出金额再核对字母。两份原卷属于同一个内容组，仍要保留各自的题号和选项顺序。

![题库复核演示，两份卷子交换选项后还选 B 吗？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/questions.png)

### 04　课堂投屏 · 怎样私下看答案，又不让全班提前看到？

让教师预览跨到第二页，观察大屏和学生端保持原页。点击「同步到全班」后再对照三端状态。这里用单页模拟三个视角。

![课堂投屏演示，怎样私下看答案，又不让全班提前看到？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/projection.png)

### 05　组卷模考 · 题库里有 15 道题，为什么凑不齐 12 道？

两个单元合计 15 道，去掉 2 道待核和 2 道重复后只剩 11 道。勾选不同单元或切换目标题量，重新核算缺口。

![组卷模考演示，题库里有 15 道题，为什么凑不齐 12 道？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/assessments.png)

### 06　批阅订正 · 学生选对了方向，为什么还要补一句？

对照首次作答与订正稿。沿原需求曲线移动可以拿到一个评分点，准确区分需求和需求量才能拿到第二个。

![批阅订正演示，学生选对了方向，为什么还要补一句？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/feedback.png)

### 07　学情报告 · 同一道题，50% 和 100% 哪个正确？

切换首次与最新作答。四人作答，两人改对，正确率从 50% 变为 100%。五人中仍有一人未交，参与率保持 80%。

![学情报告演示，同一道题，50% 和 100% 哪个正确？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/reports.png)

### 08　课程权限 · 开放讲义会让学生看到教师答案吗？

切换开放状态，检查四种身份与三份资料。只有本班学生的讲义权限应发生变化。

![课程权限演示，开放讲义会让学生看到教师答案吗？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/access.png)

### 09　界面设计 · 长课程名会把题目挤到下一行吗？

切换宽栏和窄栏，再更换长短课程名称。演示会测量题目相对面板顶部的实际位移。

![界面设计演示，长课程名会把题目挤到下一行吗？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/ui.png)

### 10　交互设计 · 一人撤销，会不会删掉同学的申请？

恢复两人申请，再分别撤销。教师端应先看到人数从 2 变为 1，最后一人退出后，待讲题数才归零。

![交互设计演示，一人撤销，会不会删掉同学的申请？](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.2.0/interaction.png)

## 使用范围与验证

演示使用本地预设场景，不连接学校系统。实际工具所能创建的文件、读取的内容和执行的操作取决于使用环境与授权范围。请勿在公开反馈中上传真实学生资料、受限试卷、内部截图或访问凭据。

- [核分脚本](skills/classroom-gradebook/scripts/audit_cells.py) 只读本地 JSON，按给定计划比较快照。参见[输入格式与适用范围](skills/classroom-gradebook/references/rules.md)。在仓库根目录用 Python 3 运行 `python3 tests/gradebook.py` 可验证 14 组虚构样例。
- [界面测量脚本](skills/classroom-ui/scripts/ui-probe.mjs) 可与已有的 Playwright 测试配合使用，示例见[界面设计技能](skills/classroom-ui/SKILL.md)。

## 许可

[Classroom Skills 非商业使用许可证 1.0](LICENSE) 是本项目的自定义许可，覆盖原创技能、提示词、参考资料、代码、测试、文档、演示和图片。许可全文包含中文与英文。由于限制商业使用，本项目不采用 OSI 开源许可。
