---
title: Part II · 概率状态估计
description: 从信息与不确定性出发，建立分布、滤波和非线性估计主线。
icon: book-open
---

# Part II · 概率状态估计

从信息与观测出发，建立概率分布、滤波和非线性估计的学习主线。

## 章节目录

| 章节 | 阅读主题 | 本章解决的问题 |
| --- | --- | --- |
| Chapter 8 | [信息与不确定性](information.md) | 什么是有效信息，为何必须维护不确定性。 |
| Chapter 9 | [观测可信度与残差](observation-validation.md) | 如何判断观测是否与当前 Belief 相容。 |
| Chapter 10 | [从 Data 到 Constraint](constraints.md) | 原始数据如何变成对状态的软约束。 |
| Chapter 11 | [从最佳估计到 Gaussian Belief](gaussian.md) | Belief 如何表示，Gaussian 为何常用。 |
| Chapter 12 | [Bayes Filter](bayes-filter.md) | 递推状态估计的概率框架。 |
| Chapter 13 | [Kalman Filter](kalman-filter.md) | 一维推导与位置-速度线性模型。 |
| Chapter 14 | [可观测性与信息强度](observability.md) | 哪些状态方向能被信息约束。 |
| Chapter 15 | [Jacobian 与线性化](jacobian.md) | 非线性模型如何局部线性化。 |
| Chapter 16 | [Extended Kalman Filter](ekf.md) | 一阶线性化下的递推滤波。 |
| Chapter 17 | [Unscented Kalman Filter](ukf.md) | 用 sigma 点传播均值与协方差。 |
| Chapter 18 | [非 Gaussian 滤波与方法选择](non-gaussian-filters.md) | 多峰与非高斯情形如何选型。 |
| 阶段总结 | [Part II 回顾与自测](summary.md) | 把信息、约束、分布与滤波串成主线。 |

> 已按课程规则合并相邻重复章并压缩口语铺垫；保留核心推导、例题与思考题。
