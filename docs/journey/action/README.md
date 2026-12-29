---
description: "先假定有一张地图。让车选路、等人、带着手臂进门，最后碰到真实桌面。"
icon: book
---

# 卷六 · 从这里到那里

端着杯子穿过窄门，半路遇见一只纸箱。等人来搬，还是倒回去绕路？到了桌边，谁知道杯子真的放稳了？

**这一卷只读三篇**

- [P01 · 门宽五十六厘米，四十厘米的车能偏多少？](planning/door.md)
- [Q02 · 箱子挡住路，还值得等二十秒吗？](navigation/wait.md)
- [R02 · 两根手指夹住了杯子，怎么还往下滑？](grasp/slip.md)

## [P · 空间里的路](planning/README.md)

从一条能画出来的路，到一条走得出来的路。

- [P01 · 门宽五十六厘米，四十厘米的车能偏多少？](planning/door.md)
- [P02 · 格子走得更少，路就一定更短吗？](planning/search.md)
- [P03 · 起点终点都能抓，中间怎么撞上柜门了？](planning/collision.md)
- [P04 · 六个关节排成格子，要搜到哪一年？](planning/sampling.md)
- [P05 · 图上能横移一格，汽车为什么办不到？](planning/steering.md)
- [P06 · 两米直线，为什么开不了五秒整？](planning/trajectory.md)
- [P07 · 一条很短的路，怎样改得平滑又不撞墙？](planning/smooth.md)

## [Q · 会变的路与任务](navigation/README.md)

在行人、纸箱和低电量中把任务做完。

- [Q01 · 看见纸箱时还有一米，真的刹得住吗？](navigation/brake.md)
- [Q02 · 箱子挡住路，还值得等二十秒吗？](navigation/wait.md)
- [Q03 · 地图只改了一格，整条路都得重算吗？](navigation/replan.md)
- [Q04 · 迎面两人总往同一边让，机器人怎么办？](navigation/encounter.md)
- [Q05 · 轨迹铺满了屋子，地上怎么还留一条灰？](navigation/coverage.md)
- [Q06 · 回充以后，哪些地方算已经扫过？](navigation/resume.md)
- [Q07 · 抓空一次，为什么不该原样再抓十次？](navigation/recovery.md)

## [R · 抓取与接触](grasp/README.md)

把能碰到改成抓得住、移得走、放得稳。

- [R01 · 停车再靠近一点，抓杯子一定更容易吗？](grasp/parking.md)
- [R02 · 两根手指夹住了杯子，怎么还往下滑？](grasp/slip.md)
- [R03 · 选了最稳的抓法，手怎么伸不进去？](grasp/candidates.md)
- [R04 · 手快碰到了，杯子被挪了两厘米怎么办？](grasp/servo.md)
- [R05 · 桌面高了五毫米，为什么夹爪越压越重？](grasp/compliance.md)
- [R06 · 手松开了，怎样才算杯子放稳了？](grasp/release.md)
- [R07 · 手腕转到头了，手指还能接着转吗？](grasp/fingers.md)
- [R08 · 两只手一起端盘子，为什么会互相较劲？](grasp/bimanual.md)

## 桌边实验

给一扇 56 厘米的门画出车心可走的范围。车宽 40 厘米，最坏误差会吃掉一侧 5 厘米，要求不碰边。把杯子伸出车外再画一次。

<details>
<summary>先猜一下，再核对</summary>

居中时每侧剩 8 厘米。若最坏误差可达 5 厘米，车心偏移必须小于 3 厘米。恰好偏 3 厘米时，最坏情况下已经贴边。载荷伸出后要重新算整机轮廓，左右可偏距离可能不同。

</details>

接着读 [卷七 · 让经验改变动作](../learning/README.md)　·　[全书地图](../README.md)
