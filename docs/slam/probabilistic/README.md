---
title: Part II · 概率状态估计
description: 从一条可疑的观测开始，推导如何更新状态，以及何时需要换一种滤波方法。
icon: chart-line
---

# Part II · 概率状态估计

同样相差一米，在室内定位中可能很反常，在粗略的卫星定位中却很常见。[Part I](../foundations/README.md) 留下的“该信谁”，现在可以分成两步来算。先判断观测与预测是否相容，再计算该修正多少。

## 这条观测值得用吗？

- [信息与不确定性](information.md)区分数据量、误差和信息价值。
- [观测可信度与残差](observation-validation.md)用新息和门控筛查异常观测。
- [从 Data 到 Constraint](constraints.md)看原始测量如何变成对状态的约束。

第一次碰到门控里的协方差矩阵，可以先看[高斯分布的符号表](gaussian.md)，读完下节的滤波推导再回来复算。

## 只测位置，为什么速度也会跟着变？

- [从最佳估计到 Gaussian Belief](gaussian.md)用均值和协方差描述一个估计。
- [Bayes Filter](bayes-filter.md)把预测与校正写成递推公式。
- [Kalman Filter](kalman-filter.md)从一维推导走到位置和速度的联合更新。
- [可观测性与信息强度](observability.md)检查哪些状态方向能被观测约束，约束又有多强。

## 模型非线性，或者位置有两个可能值呢？

- [Jacobian 与线性化](jacobian.md)解释局部近似如何得到，再看 [EKF](ekf.md) 怎样用它更新状态。
- [UKF](ukf.md)改用一组采样点传播均值和协方差。
- [非 Gaussian 滤波与方法选择](non-gaussian-filters.md)讨论多个位置假设并存时，直方图和粒子表示能保留什么。

[Part II 回顾与自测](summary.md) · [下一部分 · 空间状态估计](../spatial/README.md)
