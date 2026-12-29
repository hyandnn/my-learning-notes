---
title: 观测、Belief 与位置分布
description: 区分观测与真相，并用分布表达位置的不确定性与歧义。
icon: book-open
course: Robot Perception & SLAM
part: Part I Robot Foundations
week: 1
chapter: "3-4"
chapter_type: lecture
status: organized
tags:
  - slam
  - observation
  - belief
  - localization
  - uncertainty
---

# 观测、Belief 与位置分布

> 阅读定位：本部分以直觉和问题拆解为主。严格滤波公式在 Part II 展开。

## 本章目标

- 区分 Reality、Observation 与 Belief
- 理解 Information Fusion 融合的是信息，不只是硬件
- 说明 Localization 维护的是 Belief over Pose，而不是单个位置点

## 本章位置

Chapter 2 说明单靠运动估计会累积误差。本章处理多信息源与位置表示：

```mermaid
flowchart TD
    R["Reality"] --> O["Observation"]
    O --> B["Belief"]
    B --> P["Most Likely Pose"]
```

机器人工作对象不是 Reality，而是由 Observation 与先验共同形成的 Belief；位置点只是 Belief 的一个读数。

## 核心问题

### 传感器会告诉机器人“事实”吗？为什么不能只存一个 `(x, y, θ)`？

Camera、LiDAR、Encoder 输出的是像素、距离、轮转等测量，从不直接给出“这是桌子 / 我在 (3.2, 5.1)”。同一读数还可以对应完全不同的确定性：`±1cm` 与 `±3m` 在数值上可以相同，含义却不同。因此机器人必须维护对状态的相信程度，而不是单个真假结论或裸坐标。

## 正文

### 1. Observation 不是 Truth

真实世界可能有一张桌子，但逆光下 Camera 只输出一片黑。对人类是“看错了”，对机器人则是：它只能根据当前 Observation 更新 Belief。

```mermaid
flowchart TD
    R["Reality<br/>隐藏变量"]
    O["Observation"]
    B["Belief"]
    R -. 无法直接访问 .-> O
    O --> B
```

> 机器人永远只能获得 Observation，而不是 Truth。

### 2. 不能固定相信某一个传感器

| 场景 | 往往更可靠的信息 |
| --- | --- |
| 逆光、低纹理图像 | Encoder / LiDAR |
| 湿滑打滑 | Camera / LiDAR |
| 白墙缺乏几何特征 | 运动模型或历史 Belief |

可靠性随情境变化，需要动态评估，而不是写死“永远信 Camera”。

### 3. Information Fusion 不是 Sensor Fusion

真正被融合的是不同来源、不同可靠性的信息。同一 Camera 也可产生 Feature、光流、语义、深度等多种证据。

> Information Fusion = 综合不同证据，形成当前最合理的世界模型。

### 4. Belief 取代 True / False

冲突观测（例如 Camera 说有墙、LiDAR 说没有）不应立刻二选一，而应更新相信程度，例如 `Belief(前方有墙)` 从 `0.82` 逐步下降。这是进入概率机器人学的入口。

### 5. Localization 维护 Belief over Pose

机器人不可能知道毫米级精确位姿。它知道的是：大概在哪里，以及有多确定。长廊等重复结构还会产生多峰 Belief：相同 Observation 对应多个可能位置。

```text
位置 A：49%
位置 B：48%
位置 C：3%
```

若只保留最大值，会丢掉“A 与 B 几乎同样可能”这一关键信息。

### 6. Planning 基于 Belief；先验也会参与更新

Planning、Mapping、Control 依据的是 Belief，不是 Reality。Belief 错了，规划再精也会基于错误世界行动。Prior Knowledge（例如“鱼通常不在天上”）与 Observation 共同塑造 Belief。

不同算法是 Belief 的不同表达：Kalman Filter 用均值与协方差，Particle Filter 用粒子，Graph SLAM 用图上的联合关系。表达能力与计算成本需要权衡，这引出 Hypothesis Management。

## 关键直觉

1. 机器人不是寻找真相，而是在不确定证据中寻找最可信解释；EKF、粒子滤波、图优化都可放在这句话下理解。
2. Reality 对机器人是隐藏变量；工程接口输出的 Pose 往往只是 Belief 的最大后验读数。
3. “观测质量高”不等于“信息多”：白墙图像可以很清晰，却对定位几乎没有区分能力。

## 易混点

| 说法 | 更准确的理解 |
| --- | --- |
| Sensor Fusion | 硬件叠加 | 多源信息按可靠性综合 |
| 输出一个 Pose | Localization 完成 | 那只是 Belief 的摘要 |
| Belief 越完整越好 | 表达力更强 | 计算成本与假设管理成本同步上升 |

## 学习中的问题

<details>
<summary>Q1：Camera 看到墙，LiDAR 没测到，应该信谁？</summary>

不能简单回答“融合”。关键是：凭什么决定哪条证据更值得相信？需要考虑传感器条件、历史 Belief、环境先验、观测质量与模型预测。这会引出后续的概率更新与 Kalman Gain。
</details>

<details>
<summary>Q2：Belief 应该立刻清零，还是逐渐变化？</summary>

若原先高度相信前方有墙，单帧看不到墙也不应立刻变成 `0`，而应按观测可靠性逐步更新。这是贝叶斯更新的入口。
</details>

<details>
<summary>Q3：维护多个位置假设是不是需要更多先验？</summary>

更准确地说，需要更好的 Belief Management：保留、删除、合并或分裂哪些假设。先验可以帮助评分，但管理策略本身才是难点。
</details>

## 本章小结

1. 传感器提供 Observation，不是 Truth；机器人维护 Belief。
2. Information Fusion 融合信息，不只是堆传感器。
3. Localization 维护 Belief over Pose；位置点只是读数。
4. Planning 基于 Belief；Observation 与 Prior 共同更新它。
5. 算法差异常常是 Belief 表达方式的差异。

## 课后任务

1. 解释 Observation、Reality、Belief 的区别。
2. 说明为什么 `(3.2, 5.1)` 这个点本身不够。
3. 举一个“相同 Observation 对应多个可能 State”的例子。

## 相关笔记

- [里程计与定位漂移](odometry-and-drift.md)
- [贝叶斯更新的直觉](bayesian-thinking.md)
- 可沉淀概念：Observation、Belief over Pose、Information Fusion、Hypothesis Management

---

**换个故事再读**　[A03 · 坐在熟悉的走廊里，车怎么认出了两个自己？](../../journey/start/system/hypotheses.md)
