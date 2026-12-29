---
title: Part I · 机器人基础
description: 从车轮的读数出发，理解机器人为什么要同时保留预测和观测。
icon: book-open
---

# Part I · 机器人基础

编码器报了两米，车身只走了一米八。是哪条信息出了问题？先画出读数到位置之间的每一步，再判断该查传感器还是模型。

## 轮子走了多远，车身就走了多远吗？

- [机器人系统的信息流](robot-systems.md)把传感器、感知、定位、规划与控制放进一次任务。
- [里程计与定位漂移](odometry-and-drift.md)追踪误差怎样一步步积累，以及环境观测能补充什么。

## 看到冰箱，就能确定在厨房吗？

- [观测、Belief 与位置分布](observation-and-belief.md)区分实际位置、测量和对位置的判断。
- [贝叶斯更新的直觉](bayesian-thinking.md)把新证据和原来的判断合起来。试着手算[厨房与冰箱的例题](../../reference/bayes-worked-example.md)。

## 下一帧到来前，机器人还记得什么？

- [状态与时间连续性](state-and-time.md)讨论状态该保留哪些信息，以及马尔可夫假设能否成立。
- [从状态到模型](modeling.md)分别预测机器人将怎样运动、传感器将读到什么。
- [预测、校正与融合权重](prediction-and-correction.md)解释什么时候应更信预测，什么时候应更信观测。

读完试试[两米停车实验](../../robotics/delivery.md)。如果换成同一台机器人在湿滑地面行驶，你会先怀疑哪条假设？

[Part I 回顾与自测](summary.md) · [下一部分 · 概率状态估计](../probabilistic/README.md)
