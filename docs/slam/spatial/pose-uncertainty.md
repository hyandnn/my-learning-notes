---
title: SE(3) 上的位姿不确定性
description: 位姿协方差定义在哪一侧切空间，如何随伴随、组合和求逆传播？
icon: book-open
course: Robot Perception & SLAM
part: Part III Spatial State Estimation
week: 3
chapter: 31
chapter_type: lecture
status: organized
tags: [slam, geometry, state-estimation]
---

# SE(3) 上的位姿不确定性

## 本章目标

把高斯不确定性放在位姿的六维切空间里，并在左右扰动、换帧、组合和求逆时传播协方差。

## 本章位置

Part II 的 Belief 写在欧氏向量上。 [三维旋转、四元数与 SE(3)](se3.md) 说明位姿是 $$SE(3)$$ 的元素。本章把二者接上：名义位姿在群上，协方差在切空间。运动模型和 ICP 都会用到这里的雅可比。

## 核心问题

一个 $$4\times4$$ 位姿的“高斯分布”到底是什么？同一组物理误差，换了扰动侧或参考原点之后，协方差为什么会变？

## 前置知识

[高斯与协方差](../probabilistic/gaussian.md)、[SE(3)](se3.md) 的 $$\operatorname{Exp}$$、$$\operatorname{Log}$$ 和伴随。帧方向见 [坐标系约定与变换调试](transform-debugging.md)。

## 符号表

| 符号 | 含义 | 维度 | 单位 |
| --- | --- | --- | --- |
| $$\bar T$$ | 名义位姿 | $$4\times4$$ | $$SE(3)$$ |
| $$\delta\xi=[\delta\rho^\top,\delta\phi^\top]^\top$$ | 局部误差，平移在前 | $$6\times1$$ | $$\mathrm{m}$$，$$\mathrm{rad}$$ |
| $$P$$ | $$\delta\xi$$ 的协方差 | $$6\times6$$ | 块单位为 $$\mathrm{m}^2$$、$$\mathrm{rad}^2$$、$$\mathrm{m\cdot rad}$$ |
| $$\operatorname{Ad}_T$$ | 把右扰动式局部误差变到另一帧 | $$6\times6$$ | 见正文 |

**假设**：局部高斯和一阶传播只在名义位姿附近成立。$$\operatorname{Exp}$$ 的六维输入经 hat 后做矩阵指数。下面的组合公式固定为右扰动。

## 正文

### 协方差不放在 16 个矩阵元上

$$T$$ 只有六个自由度。最后一行是 $$[0,0,0,1]$$，旋转块还要满足 $$R^\top R=I$$、$$\det R=1$$。对 $$\operatorname{vec}(T)$$ 加十六维噪声，会让矩阵离开 $$SE(3)$$。

**定义**：名义位姿 $$\bar T$$，局部误差 $$\delta\xi\sim\mathcal N(0,P)$$。右扰动与左扰动分别是

$$
T=\bar T\operatorname{Exp}(\delta\xi^\wedge),\qquad T=\operatorname{Exp}(\delta\xi^\wedge)\,\bar T.
$$

$$T\sim\mathcal N(\bar T,P)$$ 只是这句话的简写，不是矩阵元上的普通高斯。右扰动把 $$\delta\rho$$ 放在当前体系：机器人朝世界 $$y$$ 时，$$\delta\rho=[1,0,0]^\top$$ 表示沿机体 $$x$$，世界中大约沿 $$y$$。左扰动通常沿参考系的轴。$$SE(3)$$ 不可交换，两侧不相等。具体是不是“世界系”，还取决于存的是 $$T_{WB}$$ 还是 $$T_{BW}$$。

在相容的对数分支里，

$$
\delta\xi_L=\operatorname{Ad}_{\bar T}\delta\xi_R,\qquad P_L=\operatorname{Ad}_{\bar T}P_R\operatorname{Ad}_{\bar T}^\top.
$$

因此一份 $$6\times6$$ 矩阵必须同时说明：位姿方向、左还是右、分量顺序、平移和旋转所在的帧、参考原点、单位。缺任何一项，数值相同也不表示同一种不确定性。迹 $$\operatorname{tr}(P)$$ 把 $$\mathrm{m}^2$$ 和 $$\mathrm{rad}^2$$ 加在一起，没有单一的物理大小。不能把位姿不确定性说成“是 $$0.1$$”。

分块

$$
P=\begin{bmatrix}P_{\rho\rho}&P_{\rho\phi}\\ P_{\phi\rho}&P_{\phi\phi}\end{bmatrix}.
$$

$$P_{\rho\rho}$$ 可画成位置椭球；$$P_{\phi\phi}$$ 是小角切空间里的旋转不确定性。六维整体不能画进一张三维图。交叉块表示朝向误差和位置误差相关：绕某轴的小旋转会把远处点推开。

### 点的协方差

局部固定点 $$p_B$$ 经 $$p_A=Rp_B+t$$ 变到输出帧。位姿误差与点的测量误差一阶传播为

$$
\delta p_A\approx J_T\delta\xi+J_p\delta p_B,\qquad P_{p_A}\approx J_TP_TJ_T^\top+J_pP_pJ_p^\top,
$$

二者相关时还要加交叉项。常见 $$J_p=R$$。左扰动作用在已经位于输出帧的点 $$p'$$ 上时，

$$
p'_{\mathrm{new}}\approx p'+\delta\rho+\delta\phi\times p'=p'+\delta\rho-p'^\wedge\delta\phi,
$$

$$
J_T=\begin{bmatrix}I&-p'^\wedge\end{bmatrix}.
$$

这就是 ICP 和重投影里常见的 $$3\times6$$ 结构。角度标准差约 $$1^\circ\approx0.0175\,\mathrm{rad}$$ 时，$$0.1\,\mathrm{m}$$ 处的侧向位移约 $$1.75\,\mathrm{mm}$$，$$10\,\mathrm{m}$$ 处约 $$17.5\,\mathrm{cm}$$。同一旋转方差，远点被杠杆放大。

### 伴随不只旋转对角块

$$
\operatorname{Ad}_T=\begin{bmatrix}R&t^\wedge R\\ 0&R\end{bmatrix}
$$

给出 $$\delta\phi_A=R\delta\phi_B$$，$$\delta\rho_A=R\delta\rho_B+t\times(R\delta\phi_B)$$。第二项是换原点：绕旧原点的纯旋转，会让新原点摆动。所以

$$
P_A=\operatorname{Ad}_T P_B\operatorname{Ad}_T^\top.
$$

只做 $$RP_{\rho\rho}R^\top$$ 和 $$RP_{\phi\phi}R^\top$$，在原点不同时是不完整的。$$\delta\rho_B=0$$ 而 $$\delta\phi_B\neq0$$ 时，$$\delta\rho_A=t\times R\delta\phi_B$$，新帧里不再是纯旋转。

### 右扰动下的组合与求逆

里程计不能把两段协方差逐元素相加。设真实变换为 $$A\operatorname{Exp}(a^\wedge)$$ 与 $$B\operatorname{Exp}(b^\wedge)$$，右扰动误差 $$a,b$$ 为小量。由共轭和一阶 BCH，

$$
\begin{aligned}
A\operatorname{Exp}(a^\wedge)B\operatorname{Exp}(b^\wedge)
&=AB\operatorname{Exp}((\operatorname{Ad}_{B^{-1}}a)^\wedge)\operatorname{Exp}(b^\wedge),\\
c&\approx\operatorname{Ad}_{B^{-1}}a+b.
\end{aligned}
$$

独立时

$$
P_{AC}\approx\operatorname{Ad}_{B^{-1}}P_{AB}\operatorname{Ad}_{B^{-1}}^\top+P_{BC}.
$$

若 $$\operatorname{Cov}(a,b)=C\neq0$$，再加 $$\operatorname{Ad}_{B^{-1}}C+C^\top\operatorname{Ad}_{B^{-1}}^\top$$。前一段的右扰动经后一段逆变换的伴随换到统一坐标，朝向误差还会耦合进后续平移。

求逆：

$$
(A\operatorname{Exp}(a^\wedge))^{-1}=A^{-1}\operatorname{Exp}((-\operatorname{Ad}_A a)^\wedge).
$$

逆位姿仍用右扰动书写时，误差是 $$-\operatorname{Ad}_A a$$，协方差是 $$\operatorname{Ad}_A P\operatorname{Ad}_A^\top$$。负号在二次型里消失。

这些都是小误差近似，不能当成大范围位姿高斯的精确卷积。

### 不变误差与误差状态

左不变误差 $$\eta_L=\hat T^{-1}T$$：估计和真值同时左乘 $$G$$ 时，$$\eta_L$$ 不变。右不变误差 $$\eta_R=T\hat T^{-1}$$：同时右乘 $$G$$ 时不变。

> 修订说明：课堂稿曾把左右名称写反。这里按“对哪一侧群作用保持不变”命名。右扰动局部误差不因此叫做右不变误差。

欧氏差 $$x-\hat x$$ 在换帧后结构会变。不变误差让误差定义和动力学对齐群的对称性，这是不变 EKF 的出发点。本笔记不展开其完整动力学。

误差状态滤波把四元数、位置、速度、零偏留在名义状态里，高斯只放在

$$
\delta x=[\delta p^\top,\delta v^\top,\delta\phi^\top,\delta b^\top]^\top
$$

上。更新后注入 $$q\leftarrow q\otimes\operatorname{Exp}(\delta\phi)$$、$$p\leftarrow p+\delta p$$，再把误差状态重置到零附近。完整旋转流形不是欧氏空间；小角 $$\delta\phi$$ 所在的切空间才适合 $$\mathcal N(0,P_\phi)$$。注入之后线性化点变了，协方差应按重置雅可比 $$P\leftarrow G_{\mathrm{reset}}PG_{\mathrm{reset}}^\top$$ 重写。小误差下 $$G_{\mathrm{reset}}$$ 接近单位阵，高精度实现不能默认省略。

**补推导 · 注入以后，剩下的一点角度误差往哪边转？**

沿用上面的状态顺序。位置、速度和零偏在各自固定的坐标里做加法，姿态用右乘误差。设待注入的旋转向量为 $$a=\widehat{\delta\phi}$$，实际误差为 $$a+e$$。下面用旋转矩阵，记 $$E(u)=\exp(u^\wedge)$$。注入前后，真实姿态应当相同。

$$
\bar R E(a+e)=\bar R E(a)E(\delta\phi^+).
$$

等式两边同时左乘 $$E(-a)\bar R^\top$$，得到

$$
\begin{aligned}
E(\delta\phi^+)&=E(-a)E(a+e),\\
\delta\phi^+&=J_r(a)e+O(\|e\|^2).
\end{aligned}
$$

因此，在 $$e=0$$ 处求导，若零偏块有 $$m$$ 维，

$$
\begin{aligned}
G_{\rm reset}&=\operatorname{diag}(I_3,I_3,J_r(a),I_m),\\
J_r(a)&=I_3-\tfrac12 a^\wedge+O(\|a\|^2).
\end{aligned}
$$

第一行给出重置雅可比，第二行才对注入角做小角近似。例如绕 $$z$$ 轴注入 0.1 弧度，沿 $$x$$ 的微小剩余误差会多出约为原量 −0.05 倍的 $$y$$ 分量。重置时要变换整份后验协方差，包括姿态与其他量的交叉块。

若误差和注入都改为左乘，旋转块换成 $$J_l(a)=J_r(-a)$$。若平移和旋转一起用完整的 $$SE(3)$$ 指数注入，就得对六维重置映射求导，不能直接沿用上面的分块。

参阅 [Solà 的误差状态滤波笔记 §6.3、§7.3.3](https://arxiv.org/pdf/1711.02508) 与 [Solà 等的李群微分公式（68）、（72）](https://arxiv.org/pdf/1812.01537)。


接口至少要写明 $$T_{WB}$$ 还是 $$T_{BW}$$、扰动侧、$$[\delta\rho,\delta\phi]$$ 还是相反、单位、参考原点，以及这份 $$P$$ 是注入前还是重置后。

## 公式推导

### 左扰动下点的雅可比

目标：名义点已经在输出帧，左乘小位姿后位置如何变。$$\operatorname{Exp}(\delta\xi^\wedge)\approx I+\xi^\wedge$$ 作用在齐次点上，平移增量是 $$\delta\rho$$，旋转增量把点变成 $$p'+\delta\phi\times p'$$。叉乘写成 $$-p'^\wedge\delta\phi$$，叠成

$$
J_T=\begin{bmatrix}I&-p'^\wedge\end{bmatrix}.
$$

右扰动要先把点变到体系，杠杆臂使用体系坐标，矩阵不同。一套系统只能固定一侧。

### 推导得到什么

点对位姿的灵敏度是 $$3\times6$$：三列平移是单位阵（在该扰动坐标下），三列旋转由点相对参考原点的位置决定。

### 在 SLAM 中怎么用

扫描匹配、重投影和标定都用 $$J_T$$ 把位姿增量映到点的残差，再用 $$J_TPJ_T^\top$$ 看这个点被位姿不确定性拉成什么样。远点对 $$\delta\phi$$ 更敏感，近点更看平移。

## 关键直觉

- 高斯放在切空间的小误差上，名义位姿用 $$\operatorname{Exp}$$ 注入，用 $$\operatorname{Log}$$ 取出。
- 左、右是两套坐标。伴随在它们之间转换，并负责“转一下，远处就移一截”。
- 组合协方差是伴随之后再相加。逐元素 $$P_{AB}+P_{BC}$$ 忽略了帧的旋转和杠杆。

## 思考题

### 思考题 1

两份数值相同的 $$6\times6$$ 位姿协方差，能否当成同一种不确定性？

<details>
<summary>参考答案</summary>

不能。还要核对扰动在左侧还是右侧、平移与旋转的排列、误差所在的帧、位姿是 $$T_{WB}$$ 还是 $$T_{BW}$$、旋转单位是不是弧度、参考原点是否相同。同一矩阵在不同约定下可以表示不同的物理误差。

</details>

### 思考题 2

机体中心只有旋转不确定性，为什么相机原点会有位置不确定性？

<details>
<summary>参考答案</summary>

相机和旋转中心之间有杠杆 $$t$$。小角误差使相机原点移动约 $$\delta p\approx\delta\phi\times t$$。换到相机原点后，原来的纯旋转误差出现平移分量。伴随里的 $$t^\wedge R$$ 写的就是这一项。距离越大，同一角度方差对应的位置方差越大。

</details>

## 本章小结

位姿 Belief 是名义群元素加上切空间高斯。扰动侧、帧和参考原点都属于协方差的定义。点的传播用杠杆雅可比，帧之间用伴随，右扰动组合先把前一段误差变到后一段坐标再相加。误差状态滤波只在小误差上维持高斯，注入后按重置雅可比更新协方差。

## 相关笔记

- 上一章：[坐标系约定与变换调试](transform-debugging.md)
- 下一章：[运动模型与传感器观测模型](robot-motion-models.md)
- 来源：压缩原位姿不确定性笔记。右扰动组合与求逆沿用课堂的一阶 BCH；重置雅可比按文中误差定义另行推导，来源见相应段落。

---

**换个故事再读**　[I04 · 车头只歪了一点，远处路标怎么偏那么远？](../../journey/location/localization/pose.md)
