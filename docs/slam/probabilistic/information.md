---
title: 信息与不确定性
description: 区分 Data、Observation 与 Information，并说明为何必须显式维护不确定性。
icon: book-open
course: Robot Perception & SLAM
part: Part II Probabilistic State Estimation
week: 2
chapter: "9-10"
chapter_type: lecture
status: organized
tags: [slam, information, uncertainty, observation, belief]
---

# 信息与不确定性

## 本章目标

- 区分 Data、Observation 与 Information
- 从“不确定性是否下降”理解信息
- 区分 Error、Uncertainty 与 Confidence，说明单点估计为何不完整

## 本章位置

```mermaid
flowchart TD
    A["Part I: Belief 与 State"] --> B["Data / Observation"]
    B --> C["Information"]
    C --> D["Belief Update"]
    D --> E["Estimate + Uncertainty"]
```

Part I 解释为何维护 Belief；本章说明什么叫有效信息，以及为何不确定性必须与估计一起保存。

## 核心问题

### 数据越多信息就越多吗？为什么不能只输出最佳估计？

信息不等于数据量，而是对当前未知状态的区分能力。同时，$$10\pm0.01$$ 与 $$10\pm100$$ 中心值相同，对规划与融合却完全不同——没有 Uncertainty，系统无法知道答案有多值得相信。

## 正文

### 1. Data、Observation 与 Information

| 层级 | 含义 | 示例 |
| --- | --- | --- |
| Data | 传感器原始数值 | Image、Point Cloud、IMU |
| Observation | 与状态相关的测量 | Feature、Range、Bearing |
| Information | 对 Belief 的有效约束 | 排除假设、降低协方差 |

Observation 仍受噪声、遮挡、误匹配影响，不等于 Truth。Information 也不是 Observation 的固定属性，而取决于当前 Belief：已确信在房间中央时，再看中央地标增益有限；在两峰之间摇摆时，能区分二者的地标很有价值。

直觉上：

$$
\text{Information Gain}
=
\text{Uncertainty Before}
-
\text{Uncertainty After}
$$

这是理解熵、协方差与 Fisher Information 的入口，不是本章对信息论量的严格定义。若不同 State 产生几乎相同 Observation，可区分性弱，信息也弱。

### 2. 从被动感知到主动感知

动作可以改变未来 Observation 的信息量（换视角、绕遮挡）。这连接到 Active Perception、Exploration 与 Active SLAM。

### 3. Error 与 Uncertainty

Error 依赖未知 Truth：$$e=\hat{x}-x$$。在线通常不知道 $$x$$，因此也不知道真实 Error。Uncertainty 描述对潜在 Error / State 范围的认知——“可能错多少、向哪些方向错”。

Confidence 必须说明由什么量表达（概率、方差、分类分数等），不同定义不能直接比较。

### 4. 不确定性来源与传播

来源包括传感器噪声、运动噪声、模型近似、数据关联与未观测状态。Aleatoric / Epistemic 有助于分类来源，但工程上未必能完全拆开。

Prediction 依赖不确定 State 时，不确定性会传播；非线性还会改变形状与方向。系统需要不确定性用于：融合权重、Gating、风险规划、故障诊断、主动感知。

### 5. 不确定性小不等于估计正确

| 情况 | 真实 Error | 报告不确定性 | 含义 |
| --- | --- | --- | --- |
| 理想 | 小 | 小 | 准确且自洽 |
| 保守 | 小 | 大 | 正确但不自信 |
| 可识别失败 | 大 | 大 | 知道自己不可靠 |
| 危险 | 大 | 小 | 错误且过度自信 |

错误关联、模型偏差或噪声低估会造成危险的过度自信。

## 关键直觉

> 传感器产生 Data，模型提取 Observation，只有能改变 Belief 的部分才成为 Information；成熟估计器不仅给答案，还要给出答案有多脆弱。

## 易混点

- Information ≠ Accuracy：缩小假设空间不等于单点已准。
- Observation Processing 不凭空创造信息，但可能提取或丢失任务相关部分。
- Noise 是随机性模型；Uncertainty 是对未知状态的表达。
- Residual 小或 Covariance 小，都不自动证明状态准确。

## 本章小结

$$
\boxed{
\text{Information changes belief;}\quad
\text{Estimate} = \text{point} + \text{uncertainty}
}
$$

## 思考题

### 思考题 1

为什么重复长廊中大量图像仍可能无法定位？

<details>
<summary>参考答案</summary>
不同位置可能产生近似相同的视觉 Observation，数据量增加但对位置假设区分力弱，Belief 可保持多峰。
</details>

### 思考题 2

Covariance 很小但结果错误，可能由什么造成？

<details>
<summary>参考答案</summary>
错误数据关联、模型偏差、噪声低估、未建模相关性或线性化失效，使内部 Uncertainty 与真实 Error 不一致。
</details>

## 相关笔记

- [观测、Belief 与位置分布](../foundations/observation-and-belief.md)
- [观测可信度与残差](observation-validation.md)

---

**换个故事再读**　[G02 · 知道得更多，为什么反而更拿不准？](../../journey/location/probability/entropy.md)
