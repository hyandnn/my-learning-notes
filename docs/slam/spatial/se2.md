---
title: 二维旋转与 SE(2)
description: 合法的平面旋转如何构成 SO(2)，平面位姿如何在 SE(2) 上组合、求逆并定义误差？
icon: book-open
course: Robot Perception & SLAM
part: Part III Spatial State Estimation
week: 3
chapter: "25-26"
chapter_type: lecture
status: organized
tags: [slam, geometry, state-estimation]
---

# 二维旋转与 SE(2)

## 本章目标

认出合法的平面旋转，并把平面位姿的组合、求逆、相对运动和局部误差写在 $$SE(2)$$ 上。

## 本章位置

承接 [坐标系与坐标变换](coordinate-frames.md) 里的 $$R$$ 和 $$T$$。本章先完成二维旋转群 $$SO(2)$$，再把它和平移合成 $$SE(2)$$。三维的不可交换、四元数和 $$SE(3)$$ 在下一章；协方差传播在 [位姿不确定性](pose-uncertainty.md)。

## 核心问题

二维朝向明明只是一个角，为什么不能把旋转和位姿当成普通向量来加、平均和做差？

## 前置知识

[坐标系与坐标变换](coordinate-frames.md)；矩阵乘法与行列式。

## 符号表

| 符号 | 含义 | 维度 | 范围或单位 |
| --- | --- | --- | --- |
| $$\theta$$ | 绕原点的逆时针转角 | 标量 | $$\mathrm{rad}$$；与 $$2k\pi$$ 等价 |
| $$R(\theta)$$ | 该转角的旋转矩阵 | $$2\times2$$ | $$SO(2)$$ |
| $$T(x,y,\theta)$$ | 平面刚体变换 | $$3\times3$$ | $$SE(2)$$ |
| $$\xi=[\rho_x,\rho_y,\phi]^\top$$ | 单位元附近的局部坐标 | $$3\times1$$ | $$\mathrm{m},\mathrm{m},\mathrm{rad}$$ |
| $$J$$ | 平面旋转生成元 | $$2\times2$$ | $$J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$$ |

## 正文

### 什么样的矩阵才是旋转

绕原点逆时针转 $$\theta$$：

$$
R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix},\qquad p'=R(\theta)p.
$$

$$\theta=90^\circ$$ 时 $$R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$$，把 $$[1,0]^\top$$ 送到 $$[0,1]^\top$$。第一列是转后的 $$x$$ 轴在原坐标系中的方向，第二列是转后的 $$y$$ 轴。

旋转保持长度：$$\|Rp\|=\|p\|$$ 对一切 $$p$$ 成立，当且仅当 $$R^\top R=I$$。于是 $$R^{-1}=R^\top$$。列向量因此是单位向量且互相垂直：没有拉伸、压缩或剪切。

正交还不够。$$M=\mathrm{diag}(1,-1)$$ 满足 $$M^\top M=I$$，但是关于 $$x$$ 轴的镜像，$$\det M=-1$$。

**定义**：

$$
SO(2)=\{R\in\mathbb{R}^{2\times2}\mid R^\top R=I,\ \det R=1\}.
$$

$$S$$ 表示 special（行列式 $$+1$$），$$O$$ 表示 orthogonal。它在乘法下成群：两个旋转的积仍在 $$SO(2)$$ 中；乘法可结合；单位元是 $$I$$，对应 $$0$$；逆元是 $$R^\top$$，对应 $$-\theta$$。

先转 $$\theta_1$$ 再转 $$\theta_2$$ 作用在向量上，总矩阵是 $$R(\theta_2)R(\theta_1)$$。二维里所有旋转绕同一根法向轴，因此

$$
R(\theta_2)R(\theta_1)=R(\theta_1+\theta_2)=R(\theta_1)R(\theta_2).
$$

$$SO(2)$$ 是交换群。三维旋转轴可以不同，这个等式不再成立。

矩阵仍然有用：它直接作用在向量上，能放进齐次变换，并且没有 $$179^\circ$$ 与 $$-181^\circ$$ 那种参数跳变。四个矩阵元只有 $$1$$ 个自由度 $$\theta$$。直接优化四个元素会离开 $$R^\top R=I$$。数值漂移后可用角度重算 $$R(\theta)$$，或做正交化。

### 角度是圆，不是直线

$$SO(2)$$ 与单位圆 $$S^1$$ 对应：$$\theta\equiv\theta+2k\pi$$。差必须折回一个主值区间，例如

$$
\Delta\theta=\operatorname{wrap}(\theta_2-\theta_1)\in(-\pi,\pi].
$$

$$179^\circ$$ 与 $$-179^\circ$$ 的普通差是 $$-358^\circ$$，最短旋转差是 $$2^\circ$$。普通平均 $$\frac{179+(-179)}{2}=0^\circ$$ 也错；把角映到单位圆再合成，

$$
\bar\theta=\operatorname{atan2}\!\left(\sum_i w_i\sin\theta_i,\ \sum_i w_i\cos\theta_i\right),
$$

得到接近 $$180^\circ$$ 的结果。同一结构也可写成单位复数 $$e^{i\theta}$$：复数乘法对应角度相加。三维没有这么简单的单个复数，后面改用四元数。

### 生成元

小角 $$\delta\theta$$ 时 $$\cos\delta\theta\approx1$$、$$\sin\delta\theta\approx\delta\theta$$，故

$$
R(\delta\theta)\approx I+\delta\theta\, J.
$$

**推导结果**（见文末）：$$R(\theta)=\exp(\theta J)=I\cos\theta+J\sin\theta$$。局部更新用 $$\theta$$ 或 $$\theta J$$，再映回 $$SO(2)$$，矩阵始终合法。

### 位姿不是 $$[x,y,\theta]$$ 的向量加法

**定义**：

$$
SE(2)=\left\{\begin{bmatrix}R&t\\0&1\end{bmatrix}\mid R\in SO(2),\ t\in\mathbb{R}^2\right\},
$$

$$
T(x,y,\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&x\\\sin\theta&\cos\theta&y\\0&0&1\end{bmatrix}.
$$

刚体变换保持距离：$$p_i'-p_j'=R(p_i-p_j)$$，所以 $$\|p_i'-p_j'\|=\|p_i-p_j\|$$。齐次矩阵有多于 $$3$$ 个数字，自由度仍是 $$x,y,\theta$$ 三个。

参数可以相加，组合不行。$${}^A T_C={}^A T_B\,{}^B T_C$$ 展开为

$$
R_{AC}=R_{AB}R_{BC},\qquad t_{AC}=t_{AB}+R_{AB}t_{BC}.
$$

$$t_{BC}$$ 写在 $$B$$ 的轴上，必须先乘 $$R_{AB}$$ 才能与 $$t_{AB}$$ 相加。

例：世界位姿 $$T_1=T(1,0,90^\circ)$$，再在机体坐标前进 $$1\,\mathrm{m}$$，$$T_\Delta=T(1,0,0)$$。右乘得

$$
t_2=t_1+R(90^\circ)\begin{bmatrix}1\\0\end{bmatrix}=\begin{bmatrix}1\\1\end{bmatrix},
$$

结果是 $$(1,1,90^\circ)$$，不是参数相加的 $$(2,0,90^\circ)$$。

因此 $$SE(2)$$ 一般不可交换。从单位元出发，机体增量右乘：先前进 $$1\,\mathrm{m}$$ 再左转 $$90^\circ$$ 得到 $$(1,0,90^\circ)$$；先左转再沿机体前方前进得到 $$(0,1,90^\circ)$$。$$SO(2)$$ 可交换，加上平移之后的 $$SE(2)$$ 不可交换。

### 逆、相对位姿与里程计

$$
T^{-1}=\begin{bmatrix}R^\top&-R^\top t\\0&1\end{bmatrix}.
$$

对 $$T(x,y,\theta)$$，角度为 $$-\theta$$，平移不是 $$(-x,-y)$$。

> 修订说明：课堂稿把逆平移展开写成逗号分隔的乘积。按 $$t^{-1}=-R(\theta)^\top t$$ 写成

$$
x^{-1}=-\cos\theta\, x-\sin\theta\, y,\qquad y^{-1}=\sin\theta\, x-\cos\theta\, y,\qquad \theta^{-1}=-\theta.
$$

已知世界系位姿 $${}^W T_A$$、$${}^W T_B$$，$$B$$ 相对 $$A$$ 为

$$
{}^A T_B=({}^W T_A)^{-1}\,{}^W T_B.
$$

平移先在世界系做差，再转到 $$A$$：

$$
{}^A t_B=R(\theta_A)^\top(t_B-t_A),\qquad {}^A\theta_B=\operatorname{wrap}(\theta_B-\theta_A).
$$

例：$$T_A=(1,1,90^\circ)$$，$$T_B=(1,3,90^\circ)$$。世界系差是 $$[0,2]^\top$$，乘 $$R(-90^\circ)$$ 得 $$[2,0]^\top$$，相对位姿 $$(2,0,0)$$：从 $$A$$ 看，$$B$$ 在正前方 $$2\,\mathrm{m}$$。

轮式里程计给出的是 $${}^{R_{t-1}}T_{R_t}$$，绝对位姿靠

$$
{}^W T_{R_t}={}^W T_{R_{t-1}}\,{}^{R_{t-1}}T_{R_t}
$$

递推。旋转误差会改变之后每段平移的方向，所以朝向误差会污染后续位置。这是漂移的几何来源，也是后面运动模型 Jacobian 里朝向列的来源。

位姿误差不用 $$T-\hat T$$。右误差

$$
T_{\mathrm{err}}=\hat T^{-1}T,\qquad \delta\xi=\operatorname{Log}(T_{\mathrm{err}})
$$

表示“从估计走到目标还要哪一段刚体运动”，再落到三维切空间里做最小二乘。位姿图中，预测相对位姿 $$T_i^{-1}T_j$$ 与测量 $$Z_{ij}$$ 的误差常写成

$$
e_{ij}=\operatorname{Log}(Z_{ij}^{-1}T_i^{-1}T_j).
$$

直接优化 $$[x,y,\theta]$$ 在小场景里常常能算，但角度要处理周期，增量还必须说明写在世界系还是机体系。更稳妥的做法是：状态留在流形上，增量留在切空间。

### 切空间与左右扰动

局部坐标 $$\xi=[\rho_x,\rho_y,\phi]^\top\in\mathfrak{se}(2)$$ 的 hat 矩阵是瞬时运动，不是有限位姿：

$$
\xi^\wedge=\begin{bmatrix}0&-\phi&\rho_x\\\phi&0&\rho_y\\0&0&0\end{bmatrix}.
$$

**课程使用的闭式**（$$\phi\neq0$$）：

$$
\exp(\xi^\wedge)=\begin{bmatrix}R(\phi)&V(\phi)\rho\\0&1\end{bmatrix},
$$

$$
V(\phi)=\frac{\sin\phi}{\phi}I+\frac{1-\cos\phi}{\phi}J,\qquad J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}.
$$

$$\phi\to0$$ 时 $$V(\phi)\to I$$，平移块退回 $$\rho$$。$$\phi$$ 不接近 $$0$$ 时，最终平移是 $$V(\phi)\rho$$：一边走一边转，轨迹是圆弧，不是“先直线移动再原地转”。小扰动则 $$\exp(\xi^\wedge)\approx I+\xi^\wedge$$。

右扰动 $$T\,\exp(\delta\xi^\wedge)$$ 把增量写在机体轴上；左扰动 $$\exp(\delta\xi^\wedge)\,T$$ 把增量写在参考系轴上。机器人朝向 $$90^\circ$$ 时，同样的 $$\delta\rho=[1,0]^\top$$：右扰动沿机体前方，世界系里向上；左扰动沿参考系 $$x$$，世界系里向右。Jacobian 和协方差必须固定一种约定。

同一扰动换坐标系用伴随。对 $$\xi=[\rho_x,\rho_y,\phi]^\top$$ 与 $$T=\begin{bmatrix}R&t\\0&1\end{bmatrix}$$，课程采用

$$
\operatorname{Ad}_T=\begin{bmatrix}R&-Jt\\0_{1\times2}&1\end{bmatrix}.
$$

**用一根偏心的转轴核对符号。** 我们采用列向量和上文定义的正向九十度生成元 $$J$$。从机体右扰动换到参考系左扰动，按共轭定义展开，

$$
T\xi^\wedge T^{-1}
=\begin{bmatrix}
R(\phi J)R^\top & R\rho-R(\phi J)R^\top t\\
0&0
\end{bmatrix}.
$$

平面旋转与 $$J$$ 可交换，平移块即 $$R\rho-\phi Jt$$。取 $$R=I$$、$$t=(1,0)^\top$$，机体绕自身原点以单位角速度转动，参考系下的转动项会让这个原点向上移动。附加线速度必须是 $$(0,-1)^\top$$ 才能抵消，故右上角含负号。若改用逆方向换系，要重新代入逆变换。

[对照 Solà 等的李群与伴随定义](https://arxiv.org/abs/1812.01537)

若局部误差 $$\delta\xi_B\sim\mathcal N(0,P_B)$$ 经 $$\delta\xi_A=\operatorname{Ad}_T\delta\xi_B$$ 变换，则 $$P_A=\operatorname{Ad}_T P_B\operatorname{Ad}_T^\top$$。朝向误差会在远处变成位置误差：机体前方 $$2\,\mathrm{m}$$ 处，小角 $$\delta\theta$$ 大约带来 $$\delta y\approx 2\delta\theta$$ 的横向偏移。完整的六维传播留到三维不确定性一章，结构相同。

## 公式推导

### $$SO(2)$$ 的指数映射

目标：由生成元得到 $$R(\theta)$$。已知 $$J^2=-I$$，故 $$J$$ 的幂在 $$I$$ 与 $$J$$ 之间交替变号，与 $$i^2=-1$$ 相同。矩阵指数

$$
\exp(\theta J)=\sum_{k=0}^{\infty}\frac{(\theta J)^k}{k!}=I\cos\theta+J\sin\theta=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}.
$$

偶次项收成 $$\cos$$，奇次项收成 $$\sin$$。这是标量角生成合法旋转的原型；$$SO(3)$$ 的 Rodrigues 公式是它的三维版本。

### 推导得到什么

每个实数 $$\theta$$ 都映到一个行列式为 $$1$$ 的正交矩阵；小角时一阶项就是 $$I+\theta J$$。

### 在 SLAM 中怎么用

优化更新的是 $$\delta\theta$$ 或 $$\xi$$，再用指数映射写回位姿。这样不会把旋转矩阵更新成带尺度或剪切的矩阵。

## 关键直觉

- $$[x,y,\theta]$$ 是参数，$$T$$ 才是变换。组合、求逆和误差都作用在 $$T$$ 上。
- 平面旋转可交换，平面位姿一般不可交换，因为旋转会改写下一段平移的方向。
- 状态在流形上，误差在切空间里。角度还要单独处理 $$2\pi$$ 周期。

## 思考题

### 思考题 1

$$T_A=(0,0,90^\circ)$$，机体增量“前进 $$1\,\mathrm{m}$$、不转向”。世界系终点在哪里？若把增量的 $$x$$ 直接加到世界坐标上，会得到什么？

<details>
<summary>参考答案</summary>

右乘 $$T_\Delta=T(1,0,0)$$：$$t=R(90^\circ)[1,0]^\top=[0,1]^\top$$，终点 $$(0,1,90^\circ)$$。把 $$\Delta x=1$$ 加到世界 $$x$$ 得到 $$(1,0,90^\circ)$$，那是沿世界 $$x$$ 而不是沿机体前方。两种加法对应左扰动和右扰动，不能混用。

</details>

### 思考题 2

为什么 $$179^\circ$$ 和 $$-179^\circ$$ 的算术平均不能当作朝向平均？

<details>
<summary>参考答案</summary>

这两个角在圆上只隔 $$2^\circ$$，算术平均落在 $$0^\circ$$，几乎转到了反方向。应把角映成 $$(\cos\theta,\sin\theta)$$ 再加权合成，用 $$\operatorname{atan2}$$ 取回角度。旋转矩阵本身没有这个跳变，但三个参数里的 $$\theta$$ 有。

</details>

## 本章小结

$$SO(2)$$ 是行列式为 $$1$$ 的平面旋转，一个自由度，可交换，由 $$\exp(\theta J)$$ 生成。$$SE(2)$$ 把旋转和平移合成刚体位姿：组合时平移要先旋转，求逆时平移是 $$-R^\top t$$，误差用相对变换的 $$\operatorname{Log}$$。局部增量分左右扰动，换坐标系时用伴随，不能把协方差原样搬过去。

## 相关笔记

- 上一章：[坐标系与坐标变换](coordinate-frames.md)
- 下一章：[三维旋转、四元数与 SE(3)](se3.md)
- 来源：合并原「二维旋转与 SO(2)」「二维位姿与 SE(2)」。逆平移展开按 $$-R^\top t$$ 改写，伴随的符号按下文所用的共轭定义复算。

---

**换个故事再读**　[B02 · 先走一步再左转，和先左转再走一样吗？](../../journey/start/frames/order.md)
