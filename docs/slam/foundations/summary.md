---
title: Part I 回顾与自测
description: 把系统、状态、模型、Belief 和融合串成一条主线。
icon: book-open
course: Robot Perception & SLAM
part: Part I Robot Foundations
week: 1
chapter: summary
chapter_type: summary
status: organized
tags:
  - slam
  - learning-summary
  - state-estimation
  - probabilistic-robotics
---


# Part I 回顾与自测

> 阅读定位：本部分以直觉和问题拆解为主。涉及具体滤波公式时，应同时确认模型、噪声和独立性假设；严格推导见 [Part II 的 Kalman Filter](../probabilistic/kalman-filter.md)。

## 本周定位

Week 1 原本只是 `Robot Foundations` 的入门周，但实际学习路径明显向前推进：从机器人系统结构，一路进入 Observation、Belief、Bayesian Thinking、State、Model 和 Kalman Filter 的直觉推导。

这周真正完成的不是“知道 SLAM 是什么”，而是建立了：

> 机器人是一个动态概率推理系统。

---

## 学习轨迹

### Chapter 1：模块思维

最开始的问题是：

> 为什么机器人需要 SLAM？

初始理解还停留在模块层面：

```text
Encoder -> SLAM -> Map
```

Chapter 1 建立了机器人软件信息流：

```mermaid
flowchart TD
    S["Sensor"]
    P["Perception"]
    L["Localization & Mapping"]
    PL["Planning"]
    C["Control"]

    S --> P --> L --> PL --> C
```

### Chapter 3：信息流思维

到 Chapter 3，关键词开始变成：

- Observation
- Truth
- Belief
- Confidence
- Fusion

思维从 `Camera / LiDAR / Encoder` 转向 `Information`。

### Chapter 5：概率思维

Chapter 5 开始讨论：

- Belief
- Prediction
- Prior
- Posterior

这意味着课程已经进入 Probabilistic Robotics 的核心入口：机器人不是重新认识世界，而是不断更新自己的 Belief。

### Chapter 5.5：State 思维

本周最关键的转折是对 State 的重新定义：

> State 是模型中描述系统、并在给定输入和转移模型后足以预测未来演化的变量集合。

这里不要求最小或唯一参数化。随机系统预测的是未来分布；均值和协方差描述估计，而不应自动归入物理状态。详见[状态与时间连续性](state-and-time.md)。

这个定义把 Ground Detection、Tracking、SLAM、Pose Estimation 等任务统一到同一个框架：

```mermaid
flowchart TD
    B["当前 Belief"] --> P["下一时刻预测"]
    P --> C["校正"]
    O["新观测"] --> C
    C --> B
```

### Chapter 6-8：框架思维

后半周进一步进入：

- Model
- Prediction
- Observation
- Information Gain
- Kalman Gain

此时学习目标已经从“学会某个 SLAM 算法”升级为：

> 识别机器人任务中的状态估计问题，并说明它与规划、控制等模块的关系。

---

## 本周收获

### 1. 从模块思维到信息流思维

早期容易把机器人系统看成模块拼接：

```text
Camera
LiDAR
Encoder
SLAM
Map
```

现在更应该看成：

```text
Observation
Belief
Prediction
Correction
Information Gain
```

### 2. 从算法思维到建模思维

本周最重要的变化不是知道 Kalman Filter，而是理解：

> Algorithm solves a Model, but Intelligence comes from the Model itself.

算法只是求解器，真正决定系统上限的是 State Design、Motion Model、Observation Model 和 Uncertainty Model。

### 3. 从单点答案到概率分布

Localization 输出的不是一个绝对 Pose，而是 Belief over Pose。Pose 只是 Belief 的一个读数。

### 4. 从传感器融合到信息融合

真正融合的不是 Camera、LiDAR、IMU 这些硬件，而是它们提供的信息，以及这些信息在当前场景下能减少多少不确定性。

---

## 目前短板

### 1. 抽象需要落回数学、代码和工程

当前抽象能力很强，但后续需要持续做四层来回切换：

```mermaid
flowchart TD
    T["思想"]
    M["数学"]
    C["代码"]
    E["工程"]

    T --> M --> C --> E --> T
```

否则容易停留在哲学层面。

### 2. 统一框架时要注意边界

Kalman、Particle Filter、Graph Optimization 都属于 State Estimation，但它们解决的问题并不相同。

后续要持续区分：

- 哪些东西真的统一？
- 哪些只是看起来统一？
- 哪些差异会影响工程选择？

### 3. 建模能力是优势，也是下一阶段重点

目前最突出的能力不是 SLAM 或 Vision 本身，而是建模思维：

- State 为什么这样定义？
- Prediction 为什么存在？
- Observation 为什么不能等于 State？
- Model 为什么比算法更根本？

下一阶段要把这种建模思维落到概率、公式和工程参数上。

---

## 第二阶段课程调整

第一周结束时，原先考虑从贝叶斯、卡尔曼滤波、粒子滤波直接进入 SLAM。课堂讨论后，第二周改为集中学习概率状态估计。实际学习顺序见 [Part II 的课堂记录](../probabilistic/summary.md)。

<details>
<summary>保留第一周结束时拟定的第二周计划（旧课号）</summary>

| Chapter | 主题 | 为什么放在这里 |
| --- | --- | --- |
| Chapter 9 | Information | 区分 Data、Noise、Information Gain |
| Chapter 10 | Probability | 给 Belief 提供数学语言 |
| Chapter 11 | Uncertainty | 建模 Prediction 和 Observation 的可靠性 |
| Chapter 12 | Gaussian | 理解为什么高斯在机器人中如此常见 |
| Chapter 13 | Bayes Filter | 把 Belief Update 写成递推框架 |
| Chapter 14 | Kalman Filter | 在高斯和线性假设下得到具体滤波器 |

</details>

## 下一周入口

从[信息与不确定性](../probabilistic/information.md)开始，先问“到底什么才叫信息？”这也是理解主动感知、信息增益、回环检测、探索规划和具身智能的共同起点。

## 相关笔记

- [Week 1 Chapter 1：机器人到底是什么？](robot-systems.md)
- [Week 1 Chapter 5.5：为什么机器人能够利用时间？](state-and-time.md)
- [预测、校正与融合权重](prediction-and-correction.md)
- [Part II · 概率状态估计](../probabilistic/README.md)
