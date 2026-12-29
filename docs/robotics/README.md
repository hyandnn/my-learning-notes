---
title: 跨领域练习
description: 从定位到导航与控制，沿一个故障追踪不同模块的责任。
icon: book-open
---

# 跨领域练习

## 从已有 SLAM 知识接着学

| 已经理解 | 换到机器人任务里 | 下一步 |
| --- | --- | --- |
| [预测与校正](../slam/foundations/prediction-and-correction.md) | 估计器用观测修正状态，控制器用误差调整动作 | [轮速反馈](control/feedback.md) |
| [雅可比与线性化](../slam/probabilistic/jacobian.md) | 把关节小转角映射到指尖小位移 | [柔顺控制](applications/compliance.md) |
| [差速运动模型](../slam/spatial/robot-motion-models.md) | 由计划的转弯反求轮速指令 | [路径跟踪](control/tracking.md) |
| [回环校正](../slam/mapping/loop-closure.md) | 保留连续的局部反馈，更新全局路径 | [断点续扫](planning/vacuum.md) |
| [占据与距离场](../slam/intelligence/occupancy-and-distance-field.md) | 把障碍距离变成通行条件 | [碰撞检测](planning/collision.md) |
| [具身智能](../slam/intelligence/embodied-ai.md) | 把行动结果变成下一步决策的证据 | [任务恢复](planning/tasks.md) |


## 清扫结束后，地图上还有一条白带

先区分轨迹、覆盖记录和真实清洁效果。若轨迹在门口中断，查[通行余量](planning/collision.md)。轨迹完整但条带之间有缝，查[扫幅与间距](planning/coverage.md)。若整片记录在回环后错位，查[定位修正](../slam/mapping/loop-closure.md)。

如果车轮转够了而车身没有到位，可复现[两米停车实验](delivery.md)。换成搬运任务，接着检查[夹持力](applications/grasp.md)和[任务交付条件](planning/tasks.md)。
