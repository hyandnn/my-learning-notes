---
title: 非线性最小二乘、BA 与 Factor Graph
description: 残差怎样变成 Gauss–Newton、BA 的 Schur 消元，以及变量–因子表示？
icon: book-open
course: Robot Perception & SLAM
part: Part IV Mapping and SLAM
week: 4
chapter: 42-44
chapter_type: lecture
status: organized
tags: [slam, optimization, bundle-adjustment, factor-graph]
---

# Chapter 42–44：非线性最小二乘、BA 与 Factor Graph

## 本章目标

沿一条推导看完：Gaussian 似然怎样变成加权最小二乘，非线性问题怎样迭代成线性系统，BA 怎样消掉点，Factor Graph 又怎样把同一件事说成变量和因子。

## 本章位置

前端已经给出残差和关键帧。本章是后端数学主线，合并原 Chapter 42（非线性最小二乘）、43（Bundle Adjustment）、44（Factor Graph）。Pose Graph 是只保留位姿因子的特例，放在 [下一章](loop-closure.md)。

## 核心问题

$$r_{ij} = z_{ij} - \pi(T_i P_j)$$ 之后，计算机到底在解什么？为什么可以先不解成千上万个点？

## 符号表

| 符号 | 含义 |
| --- | --- |
| $$r_i(x)$$ | 第 $$i$$ 个测量残差，已在当前线性化点取值时记作 $$r$$ |
| $$\Sigma_i,\; W_i$$ | 该测量的协方差与信息 $$W_i = \Sigma_i^{-1}$$ |
| $$J$$ | $$\partial r / \partial x$$，行对应残差分量，列对应状态增量 |
| $$H, b$$ | Gauss–Newton 近似 Hessian 与右端，$$H\Delta x = -b$$ |
| $$T_i, P_j$$ | 第 $$i$$ 个相机位姿、第 $$j$$ 个点 |
| $$x_c, x_p$$ | 所有相机增量、所有点增量堆在一起 |

位姿增量的具体坐标（李代数或左/右扰动）必须和 $$J$$ 的列一致。本章只保留正规方程的结构；某一篇论文的投影雅可比在换扰动约定后差一个符号，使用前按该约定重推。

## 基本假设

- 测量噪声独立、零均值 Gaussian 时，极大似然等价于加权平方和。先验另加项后成为 MAP。
- 在当前估计附近用一阶泰勒展开，忽略残差二阶导数，得到 Gauss–Newton。这是局部近似。
- $$W$$ 半正定时 $$J^\top W J$$ 半正定。线性化点差会带来秩亏、病态或很差的局部模型，但不会因此让这个矩阵变成不定。完整 Newton Hessian 可以不定。
- 逆矩阵写法要求满秩。有 gauge 时解线性系统，不先写 $$H^{-1}$$。$$H$$ 的逆只在 gauge 已固定、模型可辨识时才近似局部协方差。
- BA 里不同点之间没有直接测量，故点块在未消元前为块对角。点块可逆才允许按块求逆；视差不足时要先筛点、加阻尼或做秩处理。

## 公式推导

### 1. 从似然到加权最小二乘

一维测量 $$z_i = h_i(x) + \epsilon_i$$，$$\epsilon_i \sim \mathcal{N}(0, \sigma_i^2)$$，独立。似然

$$
p(z_i \mid x) \propto \exp\left( -\frac{(z_i - h_i(x))^2}{2\sigma_i^2} \right)
$$

极大化 $$\prod_i p(z_i \mid x)$$ 等价于

$$
x^* = \arg\min_x \sum_i \frac{(z_i - h_i(x))^2}{\sigma_i^2}
$$

多维残差 $$r_i$$、协方差 $$\Sigma_i$$ 时，单次测量的代价是 $$r_i^\top \Sigma_i^{-1} r_i$$。记 $$W = \Sigma^{-1}$$：

$$
E(x) = \sum_i r_i(x)^\top W_i r_i(x)
$$

信息越大（$$\Sigma^{-1}$$ 越大），这条残差越能拉动状态。

线性模型 $$z = Hx + \epsilon$$ 可以一次解完。令 $$\partial E / \partial x = 0$$：

$$
H^\top W H\, x = H^\top W z
$$

满秩时 $$x^* = (H^\top W H)^{-1} H^\top W z$$。实际计算解线性方程。SLAM 的投影

$$
u = f_x \frac{X}{Z} + c_x, \qquad v = f_y \frac{Y}{Z} + c_y
$$

以及 $$T \in SE(3)$$ 都非线性，没有这个闭式解。

### 2. Gauss–Newton

在 $$x_k$$ 附近找增量 $$x_{k+1} = x_k + \Delta x$$（流形上则是加在切空间再回映射）。一阶近似

$$
r(x_k + \Delta x) \approx r + J\Delta x, \qquad J = \frac{\partial r}{\partial x}\bigg|_{x_k}
$$

无权重时代价 $$E = (r + J\Delta x)^\top (r + J\Delta x)$$ 展开为

$$
E = r^\top r + 2 r^\top J \Delta x + \Delta x^\top J^\top J \Delta x
$$

对 $$\Delta x$$ 求导并除以 2：

$$
J^\top J\, \Delta x = -J^\top r
$$

加权情形把内积换成 $$W$$，同样展开 $$(r+J\Delta x)^\top W (r+J\Delta x)$$，得到

$$
H = J^\top W J, \qquad b = J^\top W r, \qquad H\Delta x = -b
$$

无权重推导是 $$W = I$$ 的特例。笔记原文对无权重形式展开，总结式使用 $$H = J^\top W J$$。

重复：算 $$r$$ 和 $$J$$，解增量，更新，直到步长或代价不再下降。

$$J$$ 的第 $$j$$ 列接近零，表示状态沿该方向几乎不改变残差，对应 Chapter 39 的弱可观或 gauge。$$v^\top H v$$ 大，表示这个方向信息强。

### 推导得到什么

每一步把非线性残差换成当前点的线性最小二乘。$$H$$ 是忽略 $$\sum_i r_i \nabla^2 r_i$$ 之后的近似 Hessian。靠近最优点且残差较小时，丢掉的二阶项较小。

### 在 SLAM 中怎么用

所有高斯因子，不管来自图像、里程计还是 GPS，都是往 $$H$$ 和 $$b$$ 里加一块 $$J_i^\top W_i J_i$$ 与 $$J_i^\top W_i r_i$$。因子不连接的变量，对应块为零，矩阵稀疏。

### 3. 阻尼与鲁棒核

高斯–牛顿步在线性化很差时可能使代价上升。Levenberg–Marquardt 解

$$
(H + \lambda I)\Delta x = -b
$$

$$\lambda$$ 很小，步子接近高斯–牛顿；$$\lambda$$ 很大时 $$H + \lambda I \approx \lambda I$$，$$\Delta x \approx -b/\lambda$$，沿梯度方向小步走。$$\lambda$$ 按这步是否真的降低代价来增减。这是信赖域的一种实现：模型不可信就缩短步长。

平方损失对外点敏感：残差从 1 到 20，贡献从 1 到 400。鲁棒损失改成 $$\rho(s)$$，其中 $$s = r^\top W r \ge 0$$。小残差 $$\rho(s) \approx s$$；大残差增长变慢，相当于把可疑测量的权重降下来。

> **修订说明：** 鲁棒损失统一为 $$\rho(s)$$，$$s = r^\top W r$$。不能把输入写成 $$r^2$$ 的同时又要求 $$\rho(r) \approx r^2$$。$$J^\top W J$$ 在 $$W$$ 半正定时保持半正定。完整 Newton Hessian 才可能不定。$$H^{-1}$$ 不能在 gauge 未定时当成协方差。

代价下降只说明当前线性化模型下的目标变小，不能区分局部极小和错误关联。

## BA：点与相机一起动

### 代价与稀疏性

PnP 固定点，只解一个 $$T$$。BA 的变量是

$$
X = [T_1, \ldots, T_N,\; P_1, \ldots, P_M]
$$

$$
E = \sum_{(i,j)\in\mathcal{O}} r_{ij}^\top \Omega_{ij} r_{ij}, \quad
r_{ij} = z_{ij} - \pi(T_i P_j), \quad
\Omega_{ij} = \Sigma_{ij}^{-1}
$$

一条观测只依赖 $$T_i$$ 和 $$P_j$$。因此 $$\partial r_{ij}/\partial T_k = 0$$（$$k \ne i$$），$$\partial r_{ij}/\partial P_l = 0$$（$$l \ne j$$）。把增量分成相机 $$x_c$$ 与点 $$x_p$$：

$$
\begin{bmatrix} H_{cc} & H_{cp} \\ H_{pc} & H_{pp} \end{bmatrix}
\begin{bmatrix} \Delta x_c \\ \Delta x_p \end{bmatrix}
= -\begin{bmatrix} b_c \\ b_p \end{bmatrix}
$$

点与点之间没有因子，$$H_{pp}$$ 在消元前是块对角的，每块约 $$3\times 3$$。

### Schur 补

点通常远多于相机。从第二块行解

$$
\Delta x_p = -H_{pp}^{-1}(b_p + H_{pc}\Delta x_c)
$$

代回第一块行：

$$
\left(H_{cc} - H_{cp} H_{pp}^{-1} H_{pc}\right)\Delta x_c
= -b_c + H_{cp} H_{pp}^{-1} b_p
$$

左端矩阵 $$S$$ 是相机约化系统，称为 Schur 补。先解 $$\Delta x_c$$，再回代 $$\Delta x_p$$。$$H_{pp}^{-1}$$ 按点分成许多 $$3\times 3$$，不必反演整块稠密矩阵。消元后，同时看见同一点的相机之间会出现填充（fill-in），$$S$$ 比 $$H_{cc}$$ 更密，但维数仍是相机而不是点。

> **修订说明：** $$H_{pp}^{-1}$$ 要求被消的点块可逆。缺视差时先筛点、加阻尼或做秩处理。这次消元加回代，求的是**当前线性化**里的联合更新。永久边缘化则会把该信息冻在当时的线性化点上，二者不能互换。局部协方差同样要先处理 gauge。

局部 BA 只把共视窗口里的相机和点放进 $$x_c, x_p$$，边界关键帧固定。单目 BA 仍有 Chapter 39 的尺度 gauge，除非窗口被固定帧或绝对尺度锚住。

重投影在像素上比较，是因为测量噪声模型写在图像上。直接比较两个三角化点，等于把不确定的深度当成了独立测量。远点对平移迟钝，有时仍能约束旋转，因为方向对 $$R$$ 敏感。

一条观测的雅可比分成两块：对位姿的导数和对点的导数。深度很大时，点沿视线移动引起的像素变化很小，对平移的列接近 Chapter 39 的弱可观；绕光轴以外的小旋转仍可能改变射线方向。因此“远点没有用”不成立，它常常更像一个方向观测。内参若也放进状态，焦距和深度会在投影里相乘，短基线下两者难以分开。在线系统通常固定已标定的内参，只在有足够视差和视场覆盖时才把焦距放进优化。本笔记不给出某个特定相机模型的展开式；换针孔、鱼眼或扰动约定时，应重算这两块导数，并与残差对位姿的左右约定一致。

初值来自前端：PnP 或本质矩阵给出位姿，三角化给出点。这个顺序是因为投影的线性化范围不大，从零位姿开始的高斯–牛顿步常常无效。优化之后仍要用 $$\chi^2$$ 一类的门限再剔点，因为内点和外点的划分依赖当前残差。剔点改变 $$J$$ 和 $$W$$，所以要再迭代几轮，而不是只做一次求解。

BA 对初值敏感：投影强非线性，错误关联会把解拉进别的极小。鲁棒核和 $$\chi^2$$ 门限用来丢掉与当前解差得过大的观测。内点判定依赖当前估计，所以要交替做“优化—剔点”。

## Factor Graph：同一优化的分解

### 概率到因子

独立测量把联合分布写成局部函数的乘积：

$$
p(X \mid Z) \propto \prod_i \phi_i(X_i)
$$

$$X_i$$ 只是第 $$i$$ 个因子碰到的变量。Gaussian 因子

$$
\phi_i \propto \exp\left(-\frac12 r_i^\top \Sigma_i^{-1} r_i\right)
$$

取负对数，MAP 又回到

$$
X^* = \arg\min_X \sum_i r_i^\top \Sigma_i^{-1} r_i
$$

Factor Graph 不另造算法。它把“谁和谁有关”显式画出来，求解仍是上面的高斯–牛顿或 LM。

| 因子 | 残差（本章约定） | 连接的变量 |
| --- | --- | --- |
| 先验 / 锚 | $$r = x_0 - \bar x_0$$ | 单个位姿 |
| 相对位姿 | $$r_{ij} = \operatorname{Log}(Z_{ij}^{-1} T_i^{-1} T_j)$$ | 两个位姿 |
| 重投影 | $$r_{ij} = z_{ij} - \pi(T_i P_j)$$ | 一个位姿、一个点 |
| GPS | 位置差 $$p_t - p_{\mathrm{GPS}}$$ | 一个位置 |

BA 就是相机变量、点变量和重投影因子。Pose Graph 去掉点，只留相对位姿因子。多一个传感器，就多一种只连相关变量的因子，不必重写整个估计器。

### 消元与边缘化

求解是变量消元：选一个变量，收集它的因子，把它从线性系统里去掉，信息留在邻居上。链 $$x_1 - x_2 - x_3$$ 消掉 $$x_2$$，$$x_1$$ 与 $$x_3$$ 之间出现新因子，这就是填充。先消高度数的节点会把邻居连成一团。BA 的 Schur 补是一种固定顺序：先消点。点的邻居是看见它的相机，填充落在相机之间，而点块又是对角的，所以这个顺序通常合适。排序算法（如 AMD、COLAMD）追求的是少填充。

在线系统若丢掉旧状态 $$x_0$$，不能连同因子一起扔。边缘化计算

$$
\int p(x_0, x_1, \ldots)\, dx_0
$$

得到新先验因子，例如只连在 $$x_1$$ 上；若 $$x_0$$ 连着多个变量，新因子会同时连接那些邻居，先验变稠密。滑窗因此不能无限制加大：窗口里既有稀疏的新测量，也有一块越来越密的边缘化先验。

线性高斯下，边缘化与 Schur 补是同一类代数。差别在生命周期：BA 迭代里的 Schur 是临时消元，下一次还可以在新线性化点上重算；滑窗边缘化通常把旧信息固定在消去时的线性化点，以后不再重线性化那些被删变量。

增量平滑的目标是：新测量来了，只重算受影响的部分，而不是每次从零做完全批量优化。iSAM2 用 Bayes Tree 组织这种局部更新。本章只要求这个意图；不把某一种增量实现写成唯一算法。

## 关键直觉

- 后端是在找使加权残差平方和变小的状态。高斯–牛顿每步解 $$H\Delta x = -b$$。
- 稀疏来自因子的局部性。先消点，是因为点块对角、点又很多。
- 图是矩阵的形状。消元会填出新边。边缘化是“删变量、留信息”，并可能把信息变成稠密先验。

## 易混点

- $$H = J^\top W J$$ 是近似 Hessian，不是含二阶残差导数的完整 Newton 矩阵。
- 临时 Schur 回代仍然在求本轮的联合 $$\Delta x$$。永久边缘化把历史冻住。
- 因子图不是消息在边上跑的神经网络，也不是求解器本身。
- 观测越多越好，只在关联正确、信息方向不重复时成立。错误回环因子会沿图拉很远的变量。

## 本章小结

独立高斯测量的极大似然是加权最小二乘。非线性残差在当前点线性化后得到 $$J^\top W J\, \Delta x = -J^\top W r$$，LM 用 $$\lambda I$$ 控制步长，鲁棒核限制大残差。BA 同时优化相机和点；Schur 补利用 $$H_{pp}$$ 的块对角结构先求相机增量。Factor Graph 把同一代价写成局部因子的乘积，消元顺序决定填充，边缘化把旧状态收成先验。Pose Graph、VIO 都是换一组因子，不换这套推导。

## 学习中的问题

<details>
<summary>Q1：为什么 BA 不能只优化相机、把三角化点当成真值？</summary>

点由带噪声的射线求出，本身是不确定的。固定点等于把这部分误差全部算进位姿。联合优化让一条重投影残差同时解释相机和点。只是在 PnP 跟踪里，为了速度才暂时把地图点按住。

</details>

<details>
<summary>Q2：$$H_{pp}$$ 为什么可以按点分开求逆？</summary>

重投影因子只连接一个点和若干相机，点与点之间没有直接因子，所以未消元的 $$H_{pp}$$ 是 $$3\times 3$$ 块对角。前提是该点块可逆；几乎没有视差的点要先剔除或加阻尼。

</details>

<details>
<summary>Q3：Factor Graph 自己会优化吗？</summary>

不会。它是分解后的目标函数。真正的迭代仍是高斯–牛顿、LM，以及利用稀疏性的线性求解。图的价值是看清变量、信息和填充。

</details>

<details>
<summary>Q4：加入 GPS 为什么不用重写估计器？</summary>

GPS 是只连接位置变量的一个高斯因子，往总和里加 $$r^\top \Sigma^{-1} r$$ 即可。求解器看见的仍是 $$H$$ 和 $$b$$。能这样做，是因为原来的代价已经是因子之和。

</details>

<details>
<summary>Q5：消掉一个变量，为什么邻居会新连边？</summary>

该变量是几条因子的公共参数。把它积分或消元之后，剩余变量必须共同解释那些因子里的信息，于是出现一个同时依赖这些邻居的新因子。链上去掉中间节点，两端就会直接相连。

</details>

## 相关笔记

- 上一章：[Visual SLAM 前端与关键帧](visual-frontend.md)
- 下一章：[Pose Graph 与回环校正](loop-closure.md)
- [可观测性与 Gauge Freedom](gauge-freedom.md)

---

**换个故事再读**　[K01 · 三把尺子三个数，怎样选一个都说得通的位置？](../../journey/mapping/backend/least-squares.md) · [K02 · 照片没变，为什么可以同时挪相机和路灯？](../../journey/mapping/backend/ba.md) · [K03 · 为什么一条观测能牵动好几个未知量？](../../journey/mapping/backend/factors.md)
