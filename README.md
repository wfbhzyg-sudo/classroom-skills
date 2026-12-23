# Classroom Skills

**10 个中文 Codex 技能，给老师和教学产品开发者。** 从一张供需图、一份试卷或一次订正开始，把课堂里的判断过程写成可重复使用的工作方法。

![互动课件示例。价格上限设为 20 元时，每天需求 60 件、供给 30 件，短缺 30 件。](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.0.0/slides.png)

**先试效果**　[下载完整技能包 ZIP](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.0.0/classroom-skills-v1.0.0.zip)，解压后双击 [demo.html](demo.html)。无需账号或联网，可拖动价格线、隐藏读数、核对成绩和检查换序题。上图与下方两张图均截自这个演示，数据和题目均为虚构。

## 三分钟上手

1. 在 GitHub 的 **Releases** 中下载 `classroom-skills-v1.0.0.zip`，或用 **Code → Download ZIP** 获取源码。
2. 打开解压后的 `skills`，把需要的 `classroom-*` 文件夹复制到项目的 `.agents/skills/`。也可以全部复制。每个技能保留独立目录，例如 `.agents/skills/classroom-slides/SKILL.md`。如有同名技能，先比较内容。
3. 在该项目打开新的 Codex 会话，输入下面的示例。可按需参考 [AGENTS.md](AGENTS.md) 中的选择表。安装技能无需覆盖现有项目规则。更多目录选项见 [Codex 技能指南](https://developers.openai.com/codex/skills/)。

> 请用 $classroom-slides 设计 5 分钟的价格上限实验。需求量为 100 − 2P，供给量为 10 + P。先让学生预测，再比较上限 20、25、30 和 40 元时的结果。给我一份可离线打开的互动 HTML。

**试讲提示**　先把上限定在 20 元，短缺量与最多可成交量恰好都是 30 件。再调到 25 元，短缺量变成 15 件，最多可成交 35 件。让学生指出图上哪段距离表示短缺，哪个横坐标表示可成交量。

## 按任务挑选技能

| 教学任务 | 技能 | 可以要求的成果 |
| --- | --- | --- |
| 互动 PPT | [classroom-slides](skills/classroom-slides/SKILL.md) | 预测问题、逐步板书、图表实验与检查题 |
| 课堂投屏 | [classroom-projection](skills/classroom-projection/SKILL.md) | 遥控、私下预览和全班重连的测试路径 |
| 题库导入 | [classroom-questions](skills/classroom-questions/SKILL.md) | 题源清单、答案复核与待审项 |
| 组卷模考 | [classroom-assessments](skills/classroom-assessments/SKILL.md) | 组卷蓝图、可用题量和补考安排 |
| 批阅订正 | [classroom-feedback](skills/classroom-feedback/SKILL.md) | 评分点、证据和给学生的下一步建议 |
| 登分核分 | [classroom-gradebook](skills/classroom-gradebook/SKILL.md) | 计划变更、应保留项和逐格回读差异 |
| 学情报告 | [classroom-reports](skills/classroom-reports/SKILL.md) | 可复算的正确率、样本范围和行动建议 |
| 课程权限 | [classroom-access](skills/classroom-access/SKILL.md) | 课程、角色与可见资源的核对表 |
| 界面设计 | [classroom-ui](skills/classroom-ui/SKILL.md) | 工具栏设计、布局稳定性与多尺寸检查 |
| 交互设计 | [classroom-interaction](skills/classroom-interaction/SKILL.md) | 操作路径、异常恢复与撤销用例 |

## 两个容易漏掉的细节

### 分数一样，备注也一样吗？

![核分示例。四条虚构记录里，有一条分数没变但备注发生了变化。](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.0.0/gradebook.png)

> 请用 $classroom-gradebook 只读比较变更计划与前后快照。区分空白和零，单列未经计划的分数或备注变化。

演示页展示预设情境。实际比对可使用 [Python 核对工具](skills/classroom-gradebook/scripts/audit_cells.py)，输入格式见[逐格核对说明](skills/classroom-gradebook/references/rules.md)。工具只读本地 JSON 文件，按给定计划查差异。原始名单是否完整、公式是否正确需要另行判断。

### 题干相同，正确选项的字母会变

![题库复核示例。第二份试卷交换了前两个选项，答案应由 B 改为 A。](https://github.com/wfbhzyg-sudo/classroom-skills/releases/download/v1.0.0/questions.png)

> 请用 $classroom-questions 对照两卷，保留原题号和原答案，按选项内容独立验算。对有分歧的题先给出证据，再用 $classroom-assessments 从其余可用题中组一份草稿。

## 使用范围与验证

技能提供工作步骤和验收方法。课件的实际生成、系统读写或原生放映能力取决于使用环境。离线演示不连接学校系统，也不要求上传数据。

- [核分测试](tests/gradebook.py) 使用 Python 3 标准库，在仓库根目录运行 `python3 tests/gradebook.py` 可验证 14 组虚构样例。
- [界面测量工具](skills/classroom-ui/scripts/ui-probe.mjs) 可选，配合已有的 Playwright 测试使用，示例见界面设计技能。
- 公开反馈请使用自编题目与虚构记录。不要提交学生资料、成绩册、受限原卷、登录信息或私有系统截图。
