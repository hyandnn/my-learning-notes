---
title: 预测、校正与融合权重
description: 从状态估计循环出发，按不确定性分配预测与观测的融合权重。
icon: book-open
course: Robot Perception & SLAM
part: Part I Robot Foundations
week: 1
chapter: "7-8"
chapter_type: lecture
status: organized
tags:
  - slam
  - kalman-filter
  - prediction
  - correction
  - kalman-gain
---

# 预测、校正与融合权重

> 阅读定位：本部分以直觉和问题拆解为主。矩阵形式的 Kalman 推导在 Part II 展开。

## 本章目标

- 从问题本身推出 Prediction → Observation → Update 循环
- 区分 State 与 Observation，理解观测提供证据、模型提供解释
- 建立 Kalman Gain 的融合直觉：残差如何按不确定性修正状态

## 本章位置

Chapter 6 讲 Model。本章把模型放进持续估计循环，并回答“更信预测还是更信观测”：

```mermaid
flowchart TD
    S0["State k-1"] --> M["Motion Model"]
    M --> P["Predicted State"]
    P --> R["残差"]
    Z["Observation"] --> R
    U["预测协方差、观测模型、噪声"] --> K["Kalman Gain"]
    R --> C["状态校正"]
    K --> C
    C --> B["Updated Belief"]
```

## 核心问题

### 如何持续知道自己的位置？预测与观测不一致时如何加权？

定位服务于决策（避障、回充、规划），不是最终目的。估计循环必须先有预测，再用观测检查；当两者冲突时，不能固定五五开，而要按当前不确定性分配权重。

## 正文

### 1. State 设计服务于预测

若只需位姿且速度由输入或随机游走给出，State 可以是 `x, y, θ`；若要同时估计运动，可扩充 `vx, vy, ω`。

> 预测未来需要什么，就加入什么。

### 2. Observation 是证据，不是 State

| 传感器 | Observation |
| --- | --- |
| Encoder | 轮转 |
| Camera | 图像 / Feature / 语义 |
| IMU | 加速度 / 角速度 |
| LiDAR | 距离 / 点云 |

Observation 只提供关于 State 的证据。

### 3. Prediction First

机器人先根据已有 Belief 与 Model 形成预期，再用 Observation 检验。根源不是“必须有 Motion Model 这个名词”，而是世界具有规律（Regularity）；物理模型与学习模型都是在逼近这些规律。

### 4. 观测价值取决于任务与已有估计

白墙图像可以很清晰，却对 Localization 几乎没有区分能力。强模型也能从噪声观测中恢复可用信息。更准确的说法是：

> Observation 提供 Evidence，Model 提供 Explanation。

若预测已是 `(5,5)±1cm`，而观测是 `(5,5)±10m`，该观测的补充价值很小；反过来则信息增益大。这里的“信息增益”是直觉，不是 Kalman Gain 的定义。

### 5. 为什么平均数不够：融合权重

假设同一物理量的直接观测，误差独立、零均值且方差可信：

| Prediction | Observation | 合理直觉 |
| --- | --- | --- |
| `10m ±100m` | `12m ±1cm` | 几乎信观测 |
| `10m ±1cm` | `12m ±100m` | 几乎信预测 |
| `10m ±1m` | `12m ±1m` | 融到中间 |

> 可信度越高，话语权越大。

### 6. Kalman Gain 在回答什么

直觉上，Kalman Gain 回答：

> 当前观测残差，应怎样转化为对状态估计的修正？

一维直接观测下可看成观测权重；一般情况下，它是把观测空间残差映射到状态空间的矩阵，由预测协方差、观测模型与观测噪声共同决定。它不等于信息论中的信息增益，也不由本次观测值大小直接决定。

递推形式会随协方差更新增益，但不会自动识别打滑、逆光；噪声模型需合理设置或另加自适应。达到稳态时也可使用固定增益。

### 7. Q、R 与预测协方差

| 量 | 直觉 |
| --- | --- |
| `Q` | 过程噪声协方差 |
| `R` | 观测噪声协方差 |
| `P⁻` | 当前预测估计的误差协方差 |

打滑该进 `Q` 还是影响观测，取决于 Encoder 用作预测输入还是观测。系统性偏差未必能靠增大噪声解决。符合模型的证据可按不确定性融合；误关联、离群值与相关性需单独处理。

可用三句话记住循环：

| 组件 | 回答的问题 |
| --- | --- |
| Prediction | 按模型，现在应是什么样？ |
| Observation | 现实告诉我，现在是什么样？ |
| Kalman Gain | 残差应怎样修正状态？ |

## 关键直觉

1. Kalman Filter 不是简单降噪，而是在“相信自己（预测）”与“相信世界（观测）”之间做动态平衡。
2. 融合不是二选一；方差更大的源也可能含补充信息，但离群与相关证据不能当独立新信息硬融。
3. `Q`/`R` 表达的是对世界与传感器的理解，不只是调参旋钮。

## 易混点

| 易混 | 澄清 |
| --- | --- |
| 不确定性小 = 信息多 | 白墙可低噪声却无区分力 |
| Kalman Gain = 信息增益 | Gain 是残差到状态修正的映射 |
| 永远选方差更小的一方 | 另一源仍可能提供正交信息 |

## 学习中的问题

<details>
<summary>Q1：Prediction 来自 Motion Model、Physics 还是 Learning？</summary>

根本来源是世界规律。Physics 与 Learning 都是逼近规律的手段。
</details>

<details>
<summary>Q2：为什么不是总选不确定性更小的那个？</summary>

在独立、模型匹配的假设下，另一源即使方差更大也可能含新信息。若观测不符合模型，应先处理离群、相关性或误关联。
</details>

<details>
<summary>Q3：Gain 小是否说明观测很差？</summary>

不一定。也可能是预测已经很确定，因而观测权重变小。多维情形还要看观测方向与观测矩阵，不能把矩阵元素直接当成传感器质量分数。
</details>

<details>
<summary>Q4：若预测来自已看过同一图像的网络，还能直接 Kalman 融合吗？</summary>

融合问题仍在，但两路误差可能相关，不能当作独立证据重复融合；是否可用某次 Kalman 更新取决于模型、分布与相关性。
</details>

## 本章小结

1. 定位服务于决策；State 设计来自预测需要。
2. Observation 是证据，Model 是解释；循环是预测后校正。
3. 观测价值取决于能否降低当前任务相关的不确定性。
4. Kalman Gain 按预测协方差、观测模型与噪声把残差映射为状态修正。
5. `Q`/`R` 是对世界的建模；离群与相关性需要额外处理。

## 课后任务

把移动目标跟踪写成状态估计问题：State、Observation、Prediction Model、Correction 来源，以及如何评估两侧不确定性。

## 相关笔记

- [从状态到模型](modeling.md)
- [Part I 回顾与自测](summary.md)
- [Kalman Filter 的一维推导](../probabilistic/kalman-filter.md)
- 可沉淀概念：Prediction / Correction、Kalman Gain、Q/R、Information Gain（直觉）

## 修订说明

合并原 Chapter 7（预测与校正）与 Chapter 8（Kalman Gain 直觉）；保留对 Gain≠信息增益、`Q`/`R`/`P⁻` 区分，以及独立性与离群边界的修订结论。

---

**换个故事再读**　[H01 · 车说走了十米，门牌说九米，该往哪边改？](../../journey/location/filters/predict.md)
