---
name: classroom-ui
license: "Classroom Skills Noncommercial License 1.0"
description: "设计或评审教学产品的界面，处理按钮取舍、工具栏、题目布局、内容层级、响应式适配与布局跳动。涉及返回路径或多端状态时可配合 classroom-interaction。"
---

# 教学产品的界面设计

先确定这一屏要让谁做完哪件事。学生读题、教师密集批阅、教室后排看投影，三者的信息密度不同。已有产品先复用组件与视觉语言。只评审时交付有证据的问题和可验证的改法；实现时保护计分、权限与作答状态。

## 从任务安排空间

1. 列出必须一直可见的内容和动作。把翻题靠近题号，把保存状态放到书写区域附近。能从入口确定的条件免选，同一操作合并重复入口。用位置、对齐和留白表达层级，删去复述标题的小字。保留失败原因与恢复动作。
2. 给同排按钮共同的容器和尺寸规则，让标题、返回和主要动作在同级页面保持位置。状态槽按最长合理文案留位。长名称允许换行，不让它压扁相邻按钮。点击统计数字看到的记录要与统计范围一致。
3. 按真实容器而非设备名称决定分栏。手机先保留读题与答题的连续性，键盘弹出后仍能继续输入。平板考虑分屏和旋转。桌面用足可用宽度，长文保持舒适行长。大屏投影用后排可读的图例、刻度和单位，文字与线型共同区分含义。
4. 单独试空列表、长题干、加载失败、切换语言和选中态。先为图片、计数和边框留位。可点击的项目与静态标签要能分清，键盘焦点清晰。避免整页缩小、裁掉内容或依赖悬停。尊重减少动态偏好。

## 如何验证

先记下允许移动和应保持稳定的区域。例：增加「申请讲解」时，按钮文案可变，题号、工具栏高度和答题纸起点保持稳定。用同一题、同一窗口尺寸和相同滚动位置对照，检查连点、旋转和返回。用虚构数据做截图。

可在已有 Playwright 测试中引入[布局测量脚本](scripts/ui-probe.mjs)。替换为页面中唯一的选择器，在动作前后等待布局就绪。脚本读取尺寸和命中位置，不收集页面正文。

```js
import { measureUI, compareUI } from './scripts/ui-probe.mjs'
const targets = { question: '#question', sheet: '#sheet' }
const before = await measureUI(page, targets)
await page.getByRole('button', { name: '申请讲解' }).click()
await page.getByRole('button', { name: '撤销申请' }).waitFor()
const after = await measureUI(page, targets)
console.log(compareUI(before, after))
```

查看 findings 中的位移及未测到的对象，另查 hits 和 overflowX。默认容差 1 个 CSS 像素，可按设计调整。几何稳定仍需配合实际点击、截图和读题体验验证。
