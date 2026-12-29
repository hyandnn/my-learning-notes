---
description: 跟着一台绕屋一圈的机器人，从里程计漂移读到回环校正。
icon: location-crosshairs
---

# 定位与建图 · SLAM

机器人从充电座出发，绕客厅一圈，又看到了充电座。可它画出的地图上，起点和终点隔着半米。**该改最后一次定位，还是要把刚走过的路也一起改掉？**

第一次读，从[机器人系统的信息流](foundations/robot-systems.md)开始。复习时，选下面最难解释的一问，先做对应的自测。

## 基础主线 · 从观测到地图

**[Part I · 机器人基础](foundations/README.md)**　[自测](foundations/summary.md)

车轮转过的圈数没记错，车身怎么会少走一段？分清传感器读数、运动模型和待估计的状态。

**[Part II · 概率状态估计](probabilistic/README.md)**　[自测](probabilistic/summary.md)

里程计和相机相差半米，该信谁？先看这次观测是否可信，再用不确定性计算校正量。

**[Part III · 空间状态估计](spatial/README.md)**　[自测](spatial/summary.md)

相机看到的充电座，在地图上到底在哪里？把坐标变换、数据关联和已知地图定位连起来。

**[Part IV · 建图与 SLAM](mapping/README.md)**　[自测](mapping/summary.md)

如果地图也有误差，重回起点时该怎样修正整段轨迹？从联合估计读到回环和图优化。

## 选读 · 地图要拿来做什么

[Part V · 现代机器人智能](intelligence/README.md)有四组专题。想接着做导航，可以先读[占据与距离场](intelligence/occupancy-and-distance-field.md)，再用[车身轮廓](../robotics/planning/collision.md)判断窄门能否通过。想研究决策，可以从[世界模型](intelligence/world-model.md)读到[任务恢复](../robotics/planning/tasks.md)和[闭环评价](../robotics/autonomy/evaluation.md)。

## 动手复习

[两米送物实验](../robotics/delivery.md)只需要 Part I 的里程计直觉。先写下你会用什么证据判断车身是否到达，再对照实验里的轮速和停车位置。

[原课号与合并记录](study-plan.md) · [其他学习路线](../roadmap.md) · [跨领域练习](../robotics/README.md)

**从故事切入**　[G01 · 看见冰箱，就一定在厨房吗？](../journey/location/probability/fridge.md) · [H04 · 两次位置读数，为什么隔得越近速度越难算？](../journey/location/filters/observability.md) · [J01 · 位置要靠地图，地图又要靠位置，第一步怎么办？](../journey/mapping/slam/first-map.md) · [K04 · 绕一圈回到门口，谁来证明真的是这扇门？](../journey/mapping/backend/loop.md)
