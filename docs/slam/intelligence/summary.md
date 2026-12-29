---
title: Part V 回顾与自测
description: 串联地图表示、智能 SLAM、神经场景与具身智能，并做综合自测。
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter_type: summary
status: organized
tags: [slam, summary, modern-robot-intelligence]
---

# Part V 回顾与自测

## 本章目标

用一条主线串起现代机器人智能，并检查各章是否还能对上 State / Observation / Model / Update / Query。

## 本章位置

Part V 的最后一页。统一问题语言见 [统一框架](unified-framework.md)，目录见 [README](README.md)。

## 主线

地图表示先分清表示、估计与查询（[Chapter 49](map-representation.md)）。Occupancy、TSDF、ESDF 分别服务占据判断、表面融合与距离查询（[Chapter 50](occupancy-and-distance-field.md)）。稠密建图把深度融成可维护表面，并与定位互相约束（[Chapter 51](dense-mapping.md)）。

语义把类别与实例写入持久空间状态（[Chapter 52](semantic-slam.md)）；动态把静动态拆开，避免污染静态地图（[Chapter 53](dynamic-slam.md)）；学习式模块改观测与关联，但仍需误差模型与几何验证（[Chapter 54](learning-based-slam.md)）。

NeRF 把场景写成连续场并用体渲染接回观测（[Chapter 55](neural-implicit-nerf.md)）；3DGS 用可投影 Gaussian 原语加速合成（[Chapter 56](gaussian-splatting.md)）；神经 / 高斯 SLAM 再把可微观测接回跟踪、建图与回环（[Chapter 57](neural-gaussian-slam.md)）。

World Model 在动作条件下预测未来（[Chapter 58](world-model.md)）；空间世界模型补上记忆与对象持续性（[Chapter 59](spatial-world-model.md)）；具身智能把估计与决策闭环（[Chapter 60](embodied-ai.md)）；学习式策略与 VLA 决定行动接口（[Chapter 61](learning-based-robot-intelligence.md)）。统一框架把五部分放回同一问题语言（[Chapter 62](unified-framework.md)）。

```text
几何 / 概率地图
  → 语义 / 动态 / 学习式 SLAM
  → 神经与高斯场景表示
  → World Model / 空间记忆
  → Embodied AI / 策略与 VLA
  → 任务闭环与系统评价
```

## 各章留下的计算对象

| 章 | 记住的对象 | 不要把它说成 |
| --- | --- | --- |
| 49 | Representation / Estimation / Query | 一种地图数据结构通吃所有任务 |
| 50 | Log Odds、TSDF 加权融合、ESDF 距离查询 | Occupancy、TSDF、ESDF 可互相替代 |
| 51 | 表面融合与 frame-to-model | 点云堆叠等于稠密地图 |
| 52 | 跨帧语义后验与实例关联 | 单帧 segmentation 就是 Semantic SLAM |
| 53 | 静动态状态拆分与运动模型 | 动态观测只是要滤掉的噪声 |
| 54 | 学习输出 + 误差模型 + 几何验证 | 网络替代了可观测性 |
| 55 | 场参数 + volume rendering | 渲染质量等于机器人可用地图 |
| 56 | Gaussian 原语、投影、alpha compositing | 3DGS 只是更快的 NeRF 换皮 |
| 57 | 可微观测下的 tracking / mapping | 新表示自动解决回环与安全 |
| 58 | action-conditioned 状态预测 | 世界模型是完整物理模拟器 |
| 59 | 空间记忆与 object permanence | 看不见就可以从状态里删掉 |
| 60 | POMDP 与主动感知 | 具身智能等于人形外观 |
| 61 | 策略 / VLA 与动作接口 | VLA 使显式 SLAM 一律多余 |
| 62 | 统一比较模板与系统评价分层 | 所有模块必须同一优化器 |

## 十个判断

1. 地图是任务导向的世界表示，不是世界本身。
2. 占据、表面距离与欧氏净空服务不同查询。
3. 语义与动态扩展的是状态，不只是可视化图层。
4. 学习改变观测生成方式，不取消信息与关联问题。
5. 神经场和 3DGS 提供可微观测模型，评价仍要看定位与任务。
6. World Model 的关键是行动条件下的预测，而不只是存地图。
7. 空间记忆要处理遮挡、对象持续性与检索纠错。
8. 具身闭环里，行动既可以完成任务，也可以获取信息。
9. 策略与估计通过接口协作，而不是互相取消。
10. 系统评价必须分层：感知、定位、地图、预测、任务与工程约束。

## 综合自测

1. 为什么 occupancy、TSDF、ESDF 不是互相替代的三种算法？
2. Semantic SLAM 如何处理跨帧语义冲突？为什么实例关联很重要？
3. Dynamic SLAM 中相机与物体运动的耦合如何影响可观测性？
4. 学习式观测为何仍需误差模型和几何验证？
5. NeRF 与 3DGS 共享什么渲染思想？两者的地图参数化有何不同？
6. 为什么渲染质量不能独立评价 SLAM 或障碍地图？
7. World Model 与普通地图的区别是什么？action-conditioned prediction 有何意义？
8. 为什么具身智能的通用性不能只通过机器人外形判断？
9. VLA、世界模型、显式 SLAM、运动规划可以怎样协作？
10. 如果一个机器人任务失败，如何判断是观测、状态、模型、关联、规划还是执行模块的问题？

参考思路：从各章的 state / observation / model 定义出发，先辨认信息缺失还是算法误差，再考虑表示与更新方式，最终评价真实任务。

## 相关笔记

- 统一框架正文：[Chapter 62](unified-framework.md)
- 课程计划：[课程计划与学习轨迹](../study-plan.md)
- 总目录：[SLAM 学习路线](../README.md)
- 继续练习第 10 题：[两米送物实验](../../robotics/delivery.md)逐步区分测量、模型和执行误差。
