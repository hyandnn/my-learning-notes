---
title: 导航
description: 从点到点寻路，到整间房的覆盖与补扫。
icon: route
course: Robotics
part: 导航
chapter: 概览
chapter_type: overview
status: organized
---

# 导航

门宽 56 cm，把送物车和托盘看成直径 40 cm 的圆盘。居中时两边各剩 8 cm，为什么车心偏了 4 cm 就可能超出规划余量？

## 送物车能走哪条路

从 SLAM 的[占据与距离场](../../slam/intelligence/occupancy-and-distance-field.md)出发，把“离障碍多远”换成“车身还能偏多少”。

- [第 1 课 · 构型空间与碰撞检测](collision.md)　算出门框、车身与定位误差给车心留下的空间。
- [第 2 课 · 路径搜索与采样](search.md)　手算 A* 在 5 m 和 7 m 两条路之间的选择，再看 RRT 怎样搜索关节空间。
- [第 3 课 · 轨迹与局部避障](trajectory.md)　为前 2 m 安排加减速，算出看到纸箱时还来不来得及停。

想验证车有没有停对位置，读到这里就可以做[两米停车实验](../delivery.md)。

## 扫地机如何扫完一间房

- [第 4 课 · 动态障碍与重规划](replanning.md)　门口被堵，等多久才值得绕行？
- [第 5 课 · 全屋覆盖](coverage.md)　直线总长同为 48 m，选哪个清扫方向能减少四次换行？
- [第 6 课 · 补扫与回充](vacuum.md)　地图发生回环校正后，哪些地方还得重扫？
- [第 7 课 · 任务切换与失败恢复](tasks.md)　怎样让中断、重试和恢复各有结束条件？

## 阶段练习

把第 1 课的车体包络半径从 0.20 m 改为 0.24 m，单侧余量仍为 0.05 m。第 2 课的 B–G 段经过 0.56 m 宽的门，其余路段至少宽 0.80 m，假设转弯处也足够宽。重新选择路线，说明第 3 课的速度计划还需核对什么。

<details>
<summary>参考答案</summary>

两侧合计需要超过 0.58 m，近路的门不满足要求。删掉 B–G，绕行 S → A → G，路长从 5 m 增至 7 m。新路线的直段长度与转弯位置都变了，须重新安排加减速。若载荷也变了，还应重新核对可用制动力和跟踪误差。

</details>

规划给出路线后，接着看[运动控制](../control/README.md)如何让车沿线行驶。

**从故事切入**　[P01 · 门宽五十六厘米，四十厘米的车能偏多少？](../../journey/action/planning/door.md) · [Q02 · 箱子挡住路，还值得等二十秒吗？](../../journey/action/navigation/wait.md)
