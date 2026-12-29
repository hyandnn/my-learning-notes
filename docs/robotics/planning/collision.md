---
title: 构型空间与碰撞检测
description: 从占据地图和车体轮廓推导通行条件，计算窄门留给车心的活动范围。
icon: book-open
course: Robotics
part: 导航
chapter: 1
chapter_type: lecture
status: organized
---

# 构型空间与碰撞检测

在地图上画一条穿过门洞的线很容易。送物车沿线行驶时，托盘也要穿过这扇门。怎样让规划器只查车心的位置，就能把整台车考虑进去？

## 从地图得到禁行区

[占据地图](../../slam/intelligence/occupancy-and-distance-field.md)记录各处被占据的证据。先选出可能与车体或货物相碰的高度范围，把其中的障碍投影到地面。本例把未知区域也划入禁行区。只用稀疏的定位地标，会漏掉没有特征点的门板。

车的**构型**由平面位置和朝向 $$q=(x,y,\theta)$$ 描述。所有会使车身碰到障碍的构型合起来，就是构型空间中的障碍。假设车与货物都包在以车心 $$p=(x,y)$$ 为圆心、半径 $$R$$ 的圆盘内。转动圆盘不改变轮廓，几何检查便可暂时略去朝向。

在已知自由区，用欧氏距离场查出车心到最近障碍边界的距离 $$d(p)$$。从中减去半径，得到圆盘外缘的净空。要求它大于预留距离 $$\delta$$，等价于

$$
d(p)-R>\delta \quad\Longleftrightarrow\quad d(p)>R+\delta.
$$

因此也可先把障碍向外扩张 $$R+\delta$$，再检查车心是否落在扩张区域之外。两种算法择一，避免重复扣除半径。满足硬约束后，还可给靠墙路线增加代价，让车倾向于走宽处。

## 一扇门能留多少偏移量

设门宽 $$W=0.56\,\mathrm m$$，车体半径 $$R=0.20\,\mathrm m$$。假设定位、地图边界和跟踪误差朝同侧叠加时合计不超过 0.05 m，取它为单侧余量。车心偏离门中线 $$e$$ 米时，较近一侧的距离为 $$W/2-|e|$$，故

$$
|e| < W/2-R-\delta = 0.28-0.20-0.05 = 0.03\,\mathrm m.
$$

规划的车心轨迹偏开 4 cm 就超出了预算。这里的 5 cm 是练习假设。[定位](../../slam/spatial/localization.md)给出的标准差不能直接当作误差上界。若存在两个相距很远的位姿假设，先消除定位歧义。

## 自测

门前、门后两个路点都在自由区，直连它们就能通过吗？

<details>
<summary>参考答案</summary>

连线中间仍可能擦过门框。要检查整段运动扫过的区域，粗采样会漏掉窄障碍。如果改用矩形托盘的实际轮廓，转弯时还要检查不同朝向下伸出的角。

</details>

## 来源与下一步

Lynch 与 Park 在 [Modern Robotics §10.2.1 · C-Space Obstacles](https://modernrobotics.northwestern.edu/nu-gm-book-resource/10-2-c-space-obstacles/) 用双关节机械臂说明怎样把碰撞转为构型约束。门宽和误差预算为本文算例。

[返回导航目录](README.md) · [下一课 · 从 A* 搜索到 RRT 采样](search.md)

---

**换个故事再读**　[P01 · 门宽五十六厘米，四十厘米的车能偏多少？](../../journey/action/planning/door.md)
