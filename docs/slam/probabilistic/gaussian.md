---
title: 从最佳估计到 Gaussian Belief
description: 用分布表达 Belief，并说明 Gaussian 的压缩优势与失效边界。
icon: book-open
course: Robot Perception & SLAM
part: Part II Probabilistic State Estimation
week: 2
chapter: "13-14"
chapter_type: lecture
status: organized
tags: [slam, belief, gaussian, covariance, probability-distribution]
---

# 从最佳估计到 Gaussian Belief

## 本章目标

- 区分 State、Estimate 与 Belief，比较分布 / 样本 / 参数化表示
- 理解 Gaussian 是 Belief 压缩模型，掌握 Mean、Variance、Covariance
- 认识 Gaussian 的计算优势与失效边界

## 本章位置

```mermaid
flowchart TD
    A["Constraint"] --> B["Belief over State"]
    B --> C["Histogram / Particles / Gaussian"]
    C --> D["Mean + Covariance 作为常用压缩"]
```

## 核心问题

### 为什么 Best Estimate 不完整？为何还常用 Gaussian？

真实状态 $$x$$ 未知；$$\hat{x}$$ 只是代表值；Belief 是对所有可能 $$x$$ 的相信程度：

$$
bel(x_t)=p(x_t\mid z_{1:t},u_{1:t})
$$

单点 $$\hat{x}=10$$ 不说明附近是否也可能、是否有第二峰、系统是否过度自信。完整分布昂贵，Gaussian 用 Mean 与 Covariance 做强工程折中——它是模型，不是 Reality。

## 符号表

| 符号 | 含义 | 维度 |
| --- | --- | --- |
| $$\boldsymbol\mu$$ | 均值向量 | $$n\times1$$ |
| $$\mathbf\Sigma$$ | 协方差矩阵 | $$n\times n$$ |
| $$\sigma^2$$ | 一维方差 | 标量 |

## 正文

### 1. Belief 的三种常见表示

| 表示 | 保存内容 | 优势 | 限制 |
| --- | --- | --- | --- |
| Histogram | 离散网格概率 | 直观、可多峰 | 维度灾难 |
| Particles | 带权样本 | 灵活、可多峰 | 采样误差与退化 |
| Gaussian | Mean 与 Covariance | 紧凑、高效 | 难表达偏态与多峰 |

从 Belief 到单点决策可选 MAP、Mean，或暂保留多假设。多峰时 Mean 可能落在低概率区；MAP 又丢次要假设。选择取决于损失函数与任务风险。

### 2. Gaussian 定义

一维：

$$
x\sim\mathcal N(\mu,\sigma^2),\qquad
p(x)=\frac{1}{\sqrt{2\pi\sigma^2}}
\exp\left[-\frac{(x-\mu)^2}{2\sigma^2}\right]
$$

多维：$$\mathbf{x}\sim\mathcal N(\boldsymbol\mu,\mathbf\Sigma)$$。

$$
\mu=\mathbb E[x],\qquad
\sigma^2=\mathbb E[(x-\mu)^2]
$$

$$
\mathbf\Sigma
=
\mathbb E\left[(\mathbf{x}-\boldsymbol\mu)(\mathbf{x}-\boldsymbol\mu)^\top\right]
$$

对角项是各方向方差，非对角项表达共同变化，决定误差椭圆的尺度与方向。Gaussian 对称单峰时 Mean、Median、Mode 重合；一般分布无此性质。

### 3. 为何计算方便

- 线性变换后仍为 Gaussian。
- 独立 Gaussian 噪声相加仍为 Gaussian。
- Gaussian Prior 与 Likelihood 相乘后可归一化为 Gaussian。
- 递归只需维护 Mean 与 Covariance。

若 $$\mathbf y=\mathbf A\mathbf x+\mathbf b$$ 且 $$\mathbf x\sim\mathcal N(\boldsymbol\mu,\mathbf\Sigma)$$：

$$
\mathbf y\sim\mathcal N(\mathbf A\boldsymbol\mu+\mathbf b,\mathbf A\mathbf\Sigma\mathbf A^\top)
$$

### 4. 适用边界与表示选择

- 多峰 Belief、Outlier、长尾噪声、强非线性变换后，单 Gaussian 常失效。
- Covariance 低估会造成危险过度自信。
- 错误匹配常是另一种数据生成机制，不能只当成“更大的 Gaussian Noise”。

选择表示时应考虑：是否多峰、状态维数、非线性、实时预算、初值质量、错误代价。

> Filter 的第一选择题不是“哪个算法更高级”，而是“当前 Belief 长什么样，允许怎样压缩”。Gaussian 受欢迎，是因为它在表达力与可计算性之间给出极强折中。

## 易混点

- Probability Density 可大于 1；概率是区间积分。
- Mean 不一定是最可能状态。
- 多个 Hypothesis 是尚未消除的解释，不是多个独立 Truth。

## 本章小结

$$
\boxed{
\text{State estimation maintains a belief;}\quad
\text{Gaussian} = \text{mean/covariance compression}
}
$$

## 思考题

### 思考题 1

对称双峰 Belief 为什么不适合直接输出 Mean？

<details>
<summary>参考答案</summary>
Mean 可能位于两峰之间且概率很低。应保留多假设，或按明确损失选择决策。
</details>

### 思考题 2

为什么错误匹配不能简单当作更大的 Gaussian Noise？

<details>
<summary>参考答案</summary>
错误匹配常形成偏置、长尾或另一套生成机制。强行 Gaussian 化可能严重低估极端错误概率。
</details>

## 相关笔记

- [从 Data 到 Constraint](constraints.md)
- [Bayes Filter](bayes-filter.md)
- [Kalman Filter](kalman-filter.md)

---

**换个故事再读**　[G03 · 只报一个平均位置，会把车报到墙里吗？](../../journey/location/probability/average.md) · [G04 · 定位时画的椭圆，为什么是斜的？](../../journey/location/probability/covariance.md)
