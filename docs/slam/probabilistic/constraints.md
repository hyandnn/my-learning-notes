---
title: 从 Data 到 Constraint
description: 把原始数据提成测量，再用模型写成对状态的软约束。
icon: book-open
course: Robot Perception & SLAM
part: Part II Probabilistic State Estimation
week: 2
chapter: "11.5-12"
chapter_type: lecture
status: organized
tags: [slam, constraint, data, observation, residual]
---

# 从 Data 到 Constraint

## 本章目标

- 澄清 Data、Feature、Observation 与 Constraint 的层次
- 理解 Constraint 如何连接 Observation 与 State
- 建立 Filtering 与 Optimization 的统一视角，并标明错误约束的风险

## 本章位置

```mermaid
flowchart TD
    A["Raw Data"] --> B["Feature / Measurement"]
    B --> C["Association + Observation Model"]
    C --> D["Constraint / Residual"]
    D --> E["Likelihood or Cost"]
    E --> F["Belief Update / Optimization"]
```

前一章处理观测是否可信；本章说明可信观测如何变成估计语言。

## 核心问题

### Observation 为何不能直接改 State？“提纯”的边界在哪？

Observation 通常在传感器空间，State 在状态空间。需要模型把测量写成“哪些 State 能解释观测、解释得多好”。处理链会压缩 Data，但不是找出唯一 Truth，而是按任务构造可用 Constraint。

## 正文

### 1. 四个层次

| 层次 | 回答的问题 | 示例 |
| --- | --- | --- |
| Data | 传感器记录了什么？ | 像素、点云、IMU |
| Feature | 哪些可重复结构值得描述？ | 角点、平面、线段 |
| Observation | 当前测到了什么量？ | 像素坐标、距离、角度 |
| Constraint | 该测量如何限制 State？ | 重投影误差、点面距离 |

Feature 与 Observation 在不同系统中可能重叠；关键是接口清晰。

### 2. 由模型产生约束

视觉重投影中，图像 Feature 本身不是位姿约束。结合 Landmark、相机模型与关联后：

$$
\mathbf{z}_i = h(\mathbf{x}, \mathbf{m}_i) + \mathbf{v}_i
$$

$$
\mathbf{r}_i(\mathbf{x}) = \mathbf{z}_i - h(\mathbf{x}, \mathbf{m}_i)
$$

目标不是强迫所有 Residual 为零，而是在噪声模型下找最能解释观测的 State。

### 3. 硬约束、软约束与加权

- **硬约束**：必须严格满足（如某些归一化）。
- **软约束**：允许偏差，并用权重或概率描述可信度。

传感器测量通常是软约束。若 $$\mathbf{v}\sim\mathcal{N}(\mathbf{0},\mathbf{R})$$，负对数似然（忽略常数）为：

$$
\frac{1}{2}\mathbf{r}(\mathbf{x})^\top\mathbf{R}^{-1}\mathbf{r}(\mathbf{x})
$$

$$\mathbf{R}^{-1}$$ 是 Information Matrix：噪声越小，权重通常越大。该式依赖零均值 Gaussian；非 Gaussian / Outlier 需其他似然或 Robust Loss。

### 4. 几何意义与前后端

单个约束未必确定完整 State（距离→圆，方位→射线）；多个独立约束相交才缩小可行域。约束价值不只在数量，还在方向是否互补。

```mermaid
flowchart TB
    subgraph F["Front End"]
        A["Sensor Data"] --> B["Feature / Measurement"]
        B --> C["Data Association"]
    end
    subgraph B2["Back End"]
        D["Constraint Construction"] --> E["State Estimation"]
    end
    C --> D
```

Filtering 按时序吸收约束；Optimization 常联合一组约束。划分是工程抽象：Direct Method 可直接从像素构造残差。

### 5. 约束也可能错误

错误关联、动态物体、错误模型会产生错误约束。强而错误的约束比弱噪声更危险，需要 Gating、Robust Estimation 与一致性检查。

“提纯”会删除无关自由度、压缩高维 Data，也可能丢失后续任务需要的信息；对定位最好的表示不一定适合语义或避障。

## 关键直觉

> Observation 是传感器说了什么；Constraint 是这句话对 State 排除了什么。

## 易混点

- Feature ≠ Information；重复 Feature 可能无区分力。
- Residual 为零不保证模型正确。
- 权重大只表示模型声称更可靠，不等于观测一定正确。
- 约束数量多不等于可观测；同方向重复约束可能仍退化。

## 本章小结

$$
\boxed{
\text{Data}\rightarrow\text{Measurement}\rightarrow
\text{Observation}+\text{Model}\rightarrow\text{Constraint}
}
$$

## 思考题

### 思考题 1

为什么传感器测量通常不应作为硬约束？

<details>
<summary>参考答案</summary>
测量含噪声、模型近似与异常值。硬约束会迫使状态完全满足可能错误的测量；软约束允许按不确定性权衡。
</details>

### 思考题 2

为什么同一张图像可为不同任务生成不同 Observation？

<details>
<summary>参考答案</summary>
任务选择不同 State 与约束：定位关心对应关系，避障关心深度与占据，语义关心类别与实例。
</details>

## 相关笔记

- [观测可信度与残差](observation-validation.md)
- [从最佳估计到 Gaussian Belief](gaussian.md)

---

**换个故事再读**　[G05 · 墙离我一米，究竟约束了哪个方向？](../../journey/location/probability/constraint.md)
