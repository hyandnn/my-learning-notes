---
title: 视觉／激光惯性状态估计
description: IMU 怎样与相机、激光一起约束位姿、速度和 bias？
icon: book-open
course: Robot Perception & SLAM
part: Part IV Mapping and SLAM
week: 4
chapter: 47
chapter_type: lecture
status: organized
tags: [slam, vio, lio, imu, preintegration]
---

# Chapter 47：视觉／激光惯性状态估计

## 本章目标

把 IMU 写成连接相邻状态的因子，看清速度、bias、重力怎样进入状态，以及预积分在优化里扮演什么角色。

## 本章位置

因子、gauge 和关键帧都已具备。本章把高频惯性测量收成一种新因子，与相机或激光的几何因子一起优化。它首先是里程计；加上 [回环](loop-closure.md) 和全局地图之后才是完整 SLAM。系统分层见 [现代流程](modern-slam-pipeline.md)。

## 核心问题

IMU 频率远高于图像，积分又会漂。怎样在不为每次采样都增加状态的前提下，用它约束位姿、速度和 bias？

## 符号表

| 符号 | 含义 |
| --- | --- |
| $$R_i, p_i, v_i$$ | 时刻 $$i$$ 的旋转、位置、速度。$$R_i$$ 取 IMU 到世界 |
| $$b_{g,i}, b_{a,i}$$ | 陀螺、加速度计 bias |
| $$g$$ | 世界系重力 |
| $$\Delta R_{ij}, \Delta v_{ij}, \Delta p_{ij}$$ | 从 $$i$$ 到 $$j$$ 的预积分量 |
| $$\omega_m, a_m$$ | 陀螺、加速度计读数 |

## 基本假设

- 短时内 bias 变化慢，常用随机游走：$$b_{t+1} = b_t + n_b$$。
- 预积分在某个 bias 线性化点上计算；bias 的小变化用雅可比修正，大变化应重新积分。
- 本章只给出预积分状态量和主要残差的结构，**没有**完整的噪声离散化和协方差递推，不能当作完整 VIO 实现公式。
- 单目尺度、重力与加速度 bias 的可分性依赖激励。有 IMU 不等于尺度立刻可观。
- 旋转预积分按时间顺序右乘，三维角速度经 hat 映射进入指数。

## 正文

### 为什么要融合

相机和激光提供相对缓慢、但能约束几何形状的观测。IMU 提供高频角速度和比力，适合在两帧之间传播姿态。单独使用 IMU 时，角速度积分成姿态，加速度积分成速度再积分成位置。常值加速度 bias $$b$$ 造成的位置误差约 $$\tfrac12 b t^2$$：$$b = 0.01\,\mathrm{m/s^2}$$ 时，$$10\,\mathrm{s}$$ 约 $$0.5\,\mathrm{m}$$，一小时量级到十余米。陀螺 bias 同样通过

$$
\omega_m = \omega_{\mathrm{true}} + b_g + n_g, \qquad
R_{t+1} = R_t \exp((\omega \Delta t)^\wedge)
$$

把姿态越积越偏。所以 IMU 适合短时传播，不适合单独长期定位。

互补是按时间和状态方向：陀螺的短期旋转很强，相机的长期方向更稳，激光提供尺度和结构，GPS 则是低频的全局位置。融合是这些因子约束同一状态，不是把两个位姿做平均。

### 状态里多了什么

视觉 BA 的节点可以只有位姿和点。惯性测量方程里速度是位置的变化率，bias 会进入每一次积分，因此关键帧状态写成

$$
x_i = \{ R_i,\; p_i,\; v_i,\; b_{g,i},\; b_{a,i} \}
$$

世界系速度满足

$$
\dot v = R(a_m - b_a - n_a) + g
$$

加速度计读数则是

$$
a_m = R^\top(\dot v - g) + b_a + n_a
$$

重力既是动力学里的已知方向（在可观时），也是和加速度 bias 容易混在一起的量。不估计 bias，积分漂移会很快吃掉几何修正。

十帧滑窗、每帧 15 维（旋转 3 + 位置 3 + 速度 3 + 两个 bias 各 3），仅惯导状态就约 150 维，还不含点、外参和时间偏移。这是 VIO 比纯视觉位姿优化更重的直接原因。激光惯性系统用类似的 IMU 状态，几何残差换成点到面或点到点，而不是重投影。

### 预积分

图像 20 Hz、IMU 200 Hz 时，两帧之间约有 10 次采样；IMU 到 1 kHz 则有几十次。若每次采样都成为一个状态，图的规模会随 IMU 频率涨。预积分把关键帧 $$i$$ 与 $$j$$ 之间的采样压成一个因子，输出

$$
\Delta R_{ij},\; \Delta v_{ij},\; \Delta p_{ij}
$$

旋转部分按时间右乘：

$$
\Delta R = \prod_k \exp\left( \left((\omega_k - b_g)\Delta t_k\right)^\wedge \right)
$$

它表示这段 IMU 认为的总旋转，再和 $$R_i^{-1} R_j$$ 比较。

速度、位置残差把世界系的状态差旋回到段首 IMU 系（$$R_i$$ 为 IMU 到世界）：

$$
v_j \approx v_i + g\Delta t + R_i \Delta v_{ij}
$$

$$
r_v = R_i^\top (v_j - v_i - g\Delta t) - \Delta v_{ij}
$$

$$
p_j \approx p_i + v_i\Delta t + \tfrac12 g \Delta t^2 + R_i \Delta p_{ij}
$$

$$
r_p = R_i^\top \left(p_j - p_i - v_i\Delta t - \tfrac12 g\Delta t^2\right) - \Delta p_{ij}
$$

一个 IMU 因子同时连接两端的位姿、速度和 bias。视觉因子 $$z - \pi(TP)$$ 连接的是位姿和点。激光因子连接位姿和局部几何。图上因此是一条 IMU 链，加上挂在位姿上的几何因子。

### Bias 的一阶修正

$$\Delta R, \Delta v, \Delta p$$ 依赖积分时使用的 bias。优化器改了 $$b_g, b_a$$ 之后，若每次都把原始采样重积一遍，代价很高。预积分同时保存

$$
\frac{\partial \Delta R}{\partial b_g},\;
\frac{\partial \Delta v}{\partial b_g},\;
\frac{\partial \Delta v}{\partial b_a}
$$

等雅可比，小变化时

$$
\Delta v(b + \delta b) \approx \Delta v(b) + J_b \delta b
$$

这仍是一阶线性化。bias 跳得大，近似失效，需要重新积分。

### 可观性与窗口

Chapter 39 的结论在这里成为初始化条件：重力方向使滚转、俯仰可观；全局位置和 yaw 在没有绝对观测时仍是 4 个不可观方向。单目 VIO 的度量尺度要求加速度激励，并且能把尺度、重力与加速度 bias 区分开。匀速直线、激励很弱时，尺度会停留在弱可观或不可观。

激光本身带尺度，LIO 不依赖单目那种尺度激励，但仍要估计 bias，并用几何观测防止积分漂移。

在线估计使用滑窗：旧关键帧若直接删除，会丢掉它参与过的 IMU 与几何信息。边缘化把这些信息收成先验因子，并可能在剩余变量之间产生稠密块（见 Factor Graph 一章）。窗口是精度和填充之间的折中。

IMU 还帮助前端：用短时传播得到 $$T_{\mathrm{pred}}$$，特征只在 $$\pi(T_{\mathrm{pred}} P)$$ 附近搜索。相机或激光短时失效时，IMU 可以继续传播；bias 和噪声仍在积分，能撑住的时间取决于器件、bias 是否已收敛和运动是否剧烈，不能当成长期定位。

> **修订说明：** 草稿曾把三维陀螺读数直接放进矩阵指数，现补上 hat 映射。旋转预积分为 $$\Delta R = \prod_k \exp((( \omega_k - b_g)\Delta t_k)^\wedge)$$，按时间右乘。噪声、bias 更新与线性化误差另由预积分协方差和 bias 雅可比处理。残差中的 $$R_i^\top$$ 把世界系差量转回段首。单目度量尺度要求有效加速度激励，以及 bias 与重力可区分。

> **适用边界：** 未给出完整噪声离散化与协方差递推。VIO/LIO 首先是状态估计或里程计；与回环、全局地图结合后才构成完整 SLAM。

## 关键直觉

- IMU 把两帧之间的高频运动变成一个因子，状态里因此必须有速度和 bias。
- 几何传感器纠正积分漂移；IMU 填上两帧之间的短时约束，并收紧特征搜索。
- 预积分的 bias 雅可比是为了避免每次迭代都重积分，它和 BA 里的一阶近似是同一思想。

## 易混点

- 预积分残差比较的是相对变化量，不是把加速度简单求平均再乘时间。中间旋转一直在变。
- 边缘化先验冻在消去时的线性化点。之后大的 bias 或位姿变化，会使这块先验变旧。
- “有 IMU”不自动消除单目尺度 gauge。要看激励。
- 本章公式是残差结构。协方差传播没有在笔记里推完，实现时不能只抄 $$\Delta R, r_v, r_p$$。

## 本章小结

VIO/LIO 的关键帧状态包含位姿、速度和两个 bias。预积分把帧间 IMU 采样收成 $$\Delta R, \Delta v, \Delta p$$ 及对 bias 的雅可比，残差在段首系比较状态差与预积分。几何因子提供长期校正。滑窗加边缘化控制维数。尺度和重力方向的可观性取决于传感器与运动，不取决于是否“接入了 IMU”。

## 学习中的问题

<details>
<summary>Q1：IMU 频率很高，为什么不能单独长期定位？</summary>

姿态来自角速度积分，位置来自加速度的两次积分。bias 和噪声会被积进去，位置误差可以按时间的平方增长。它适合两帧之间的传播，长期位置要靠几何或绝对观测拉回来。

</details>

<details>
<summary>Q2：为什么状态里要有速度，而不能只有位姿？</summary>

加速度计约束的是 $$\dot v$$。位置增量依赖初速度 $$v_i\Delta t$$。没有 $$v$$，帧间 IMU 因子无法同时解释位置变化和比力。

</details>

<details>
<summary>Q3：bias 被优化器改动之后，为什么不必每次都重积分？</summary>

预积分保存了对 bias 的雅可比。小的 $$\delta b$$ 用 $$\Delta(b) + J_b\delta b$$ 修正。这是一阶近似；变化大时再重积分。

</details>

<details>
<summary>Q4：相机失效两秒，VIO 为什么还能动，又为什么不能一直靠 IMU？</summary>

失效前的速度、姿态和 bias 足够做短时传播，跟踪可以暂时继续。两秒之后积分误差仍在涨，没有几何创新去修正 $$b$$ 和 $$v$$。能撑多久取决于器件和运动，没有固定秒数。

</details>

<details>
<summary>Q5：激光惯性相比单目惯性，尺度问题差在哪里？</summary>

激光测量带度量长度，尺度不靠加速度激励来“猜”。两者仍共享 IMU bias、重力和滑窗边缘化。单目则必须把尺度和 $$b_a$$、$$g$$ 区分开，激励不足时尺度留在 gauge 或弱可观方向上。

</details>

## 相关笔记

- 上一章：[Pose Graph 与回环校正](loop-closure.md)
- 下一章：[现代 SLAM 流程](modern-slam-pipeline.md)
- [可观测性与 Gauge Freedom](gauge-freedom.md)
- [非线性最小二乘、BA 与 Factor Graph](factor-graphs.md)

---

**换个故事再读**　[J05 · 关了灯，惯导能替相机撑多久？](../../journey/mapping/slam/inertial.md)
