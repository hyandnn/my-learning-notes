---
title: 三维旋转、四元数与 SE(3)
description: 三维姿态的矩阵、旋转向量与四元数如何对应，六自由度位姿如何在 SE(3) 上组合并在切空间更新？
icon: book-open
course: Robot Perception & SLAM
part: Part III Spatial State Estimation
week: 3
chapter: "27-29"
chapter_type: lecture
status: organized
tags: [slam, geometry, state-estimation]
---

# 三维旋转、四元数与 SE(3)

## 本章目标

用同一套几何语言切换旋转矩阵、旋转向量和单位四元数，并把三维位姿的组合、求逆和局部误差写在 $$SE(3)$$ 上。

## 本章位置

平面情形见 [二维旋转与 SE(2)](se2.md)：那里旋转可交换，一个角就够。三维旋转轴可以不同，参数化会出现奇异，位姿有六个自由度。轴约定和四元数存储顺序放在 [坐标系约定与变换调试](transform-debugging.md)；协方差放在 [位姿不确定性](pose-uncertainty.md)。

## 核心问题

三维朝向只有三个自由度，为什么矩阵要九个数、四元数要四个数，而且不能把六个位姿参数当成普通向量相加？

## 前置知识

[二维旋转与 SE(2)](se2.md) 中的 $$R^\top R=I$$、$$\det R=1$$、指数映射和左右扰动。叉乘与反对称矩阵在正文定义。

## 符号表

| 符号 | 含义 | 维度 | 单位或约定 |
| --- | --- | --- | --- |
| $$R$$ | 三维旋转 | $$3\times3$$ | $$SO(3)$$，右手系 |
| $$\phi=\theta u$$ | 旋转向量，轴 $$u$$ 为单位向量 | $$3\times1$$ | $$\mathrm{rad}$$；$$\theta=\|\phi\|$$ |
| $$q=[w,x,y,z]^\top$$ | Hamilton 单位四元数 | $$4\times1$$ | $$\|q\|=1$$；$$q$$ 与 $$-q$$ 同一旋转 |
| $$T$$ | 刚体位姿 | $$4\times4$$ | $$SE(3)$$ |
| $$\xi=[\rho^\top,\phi^\top]^\top$$ | 切空间坐标 / twist | $$6\times1$$ | $$\mathrm{m}$$ 与 $$\mathrm{rad}$$，平移在前 |

本章四元数乘法、旋转矩阵和角速度更新都按 Hamilton、$$[w,x,y,z]$$、右乘表示机体系增量。库若使用 $$[x,y,z,w]$$ 或相反的帧方向，公式块对调。

## 正文

### $$SO(3)$$：合法旋转，而且不可交换

**定义**：

$$
SO(3)=\{R\in\mathbb{R}^{3\times3}\mid R^\top R=I,\ \det R=1\}.
$$

列是单位正交基。$$\mathrm{diag}(1,1,-1)$$ 正交但行列式为 $$-1$$，是镜像，不属于 $$SO(3)$$。$$R^{-1}=R^\top$$。九个元素里，$$R^\top R=I$$ 给出六个独立约束（三列长度、三对正交），连续自由度是 $$9-6=3$$。$$\det R=1$$ 只是从两个离散分支里留下旋转，不再减少连续自由度。

右手系绕坐标轴：

$$
R_x(\alpha)=\begin{bmatrix}1&0&0\\0&\cos\alpha&-\sin\alpha\\0&\sin\alpha&\cos\alpha\end{bmatrix},\ 
R_y(\beta)=\begin{bmatrix}\cos\beta&0&\sin\beta\\0&1&0\\-\sin\beta&0&\cos\beta\end{bmatrix},\ 
R_z(\gamma)=\begin{bmatrix}\cos\gamma&-\sin\gamma&0\\\sin\gamma&\cos\gamma&0\\0&0&1\end{bmatrix}.
$$

固定轴依次作用时，顺序会改变结果。$$p=[0,0,1]^\top$$：先 $$R_x(90^\circ)$$ 再 $$R_y(90^\circ)$$ 得到 $$[0,-1,0]^\top$$；先 $$R_y(90^\circ)$$ 再 $$R_x(90^\circ)$$ 得到 $$[1,0,0]^\top$$。二维旋转都绕同一法向，所以可交换；三维里前一次旋转会改变后一根轴在空间中的方向。

矩阵的好处是没有参数奇异、能直接作用在向量上、逆就是转置。代价是冗余，并且 $$R+\Delta R$$ 一般离开 $$SO(3)$$。更新应写成右扰动或左扰动

$$
R_{\mathrm{new}}=R\operatorname{Exp}(\delta\phi)\quad\text{或}\quad R_{\mathrm{new}}=\operatorname{Exp}(\delta\phi)\,R,
$$

分别把 $$\delta\phi$$ 放在当前体系或参考系。浮点漂移后可用 SVD 投影回 $$SO(3)$$，或改存单位四元数并归一化。

### 欧拉角与万向锁

三个角可以参数化旋转，例如 $$R=R_z(\psi)R_y(\theta)R_x(\phi)$$，常被叫做 yaw–pitch–roll。$$XYZ$$、$$ZYX$$、$$ZXZ$$ 是不同参数化。绕固定轴（extrinsic）与绕当前机体轴（intrinsic）也不同：内旋 $$XYZ$$ 与外旋 $$ZYX$$ 可以描述同一组合，只说“先 roll 再 pitch”并不够。

欧拉角适合显示和日志。它的奇异性叫万向锁：上述 $$ZYX$$ 在 $$\theta=\pm90^\circ$$ 时，roll 与 yaw 不再能分开调节，三个参数里只剩两个有效组合。物体的朝向仍然有三个自由度。退化的是这组坐标，就像经纬度在两极失效并不表示地球少了一个方向。滤波或优化若把欧拉角当全局状态，奇异点附近的参数步长会失去明确的旋转意义。显示可以用欧拉角，更新用旋转向量或四元数。

### 旋转向量、Rodrigues 与对数

任意三维旋转都可写成绕单位轴 $$u$$ 转角 $$\theta$$，旋转向量 $$\phi=\theta u$$。向量 $$a$$ 的 hat 运算

$$
a^\wedge=\begin{bmatrix}0&-a_z&a_y\\ a_z&0&-a_x\\ -a_y&a_x&0\end{bmatrix},\qquad a^\wedge b=a\times b,
$$

给出 $$\mathfrak{so}(3)$$ 里的反对称矩阵。

**Rodrigues（定义 / 闭式）**：

$$
R=I+\sin\theta\, u^\wedge+(1-\cos\theta)(u^\wedge)^2=\exp(\phi^\wedge).
$$

作用在向量上：平行于 $$u$$ 的分量不动，垂直分量在法平面里做二维旋转，

$$
Rp=p\cos\theta+(u\times p)\sin\theta+u(u^\top p)(1-\cos\theta).
$$

$$\|\phi\|$$ 很小时，$$R\approx I+\phi^\wedge$$，即 $$Rp\approx p+\phi\times p$$。IMU 积分、重投影 Jacobian、ICP 和误差状态滤波都用这条一阶式。大角不能把旋转向量长期相加：

$$
\exp(\phi_1^\wedge)\exp(\phi_2^\wedge)\neq\exp((\phi_1+\phi_2)^\wedge),
$$

因为 $$SO(3)$$ 不可交换。旋转向量适合局部增量，不是全局线性坐标。

对数：$$\operatorname{tr}(R)=1+2\cos\theta$$，故

$$
\theta=\cos^{-1}\!\left(\frac{\operatorname{tr}(R)-1}{2}\right).
$$

$$\theta$$ 不接近 $$0$$ 或 $$\pi$$ 时

$$
\phi^\wedge=\frac{\theta}{2\sin\theta}(R-R^\top).
$$

相对旋转的局部误差是 $$e_R=\operatorname{Log}(\hat R^\top R_m)$$，三维向量，可进最小二乘或创新，而不是 $$R_m-\hat R$$。$$\theta\to0$$ 或 $$\theta\to\pi$$ 时上式数值不稳，实现应换小角分支或四元数分支。

### 四元数

四元数 $$q=w+xi+yj+zk$$，$$i^2=j^2=k^2=-1$$，$$ij=k$$，$$ji=-k$$。乘法不可交换，与三维旋转一致。向量形式

$$
q_1\otimes q_2=\begin{bmatrix}w_1w_2-v_1^\top v_2\\ w_1v_2+w_2v_1+v_1\times v_2\end{bmatrix}.
$$

表示旋转时要求单位长度 $$\|q\|=1$$。四个数减去一个约束，剩下三个自由度。轴角到四元数用半角：

$$
q=\begin{bmatrix}\cos(\theta/2)\\ u\sin(\theta/2)\end{bmatrix}.
$$

绕 $$z$$ 轴 $$90^\circ$$ 得到 $$q=[\sqrt2/2,\ 0,\ 0,\ \sqrt2/2]^\top$$。半角来自 $$S^3\to SO(3)$$ 的双覆盖：$$q$$ 与 $$-q$$ 是同一个旋转。

共轭 $$q^*=[w,-v^\top]^\top$$。单位四元数的逆就是共轭，对应 $$R^{-1}=R^\top$$。向量写成纯虚四元数 $$p_q=[0,p^\top]^\top$$ 后，

$$
p_q'=q\otimes p_q\otimes q^{-1}.
$$

只乘一侧通常会得到非零标量部。单位四元数相乘保持四维范数，但只取所得虚部通常不能保持原三维向量长度。先 $$q_1$$ 再 $$q_2$$ 的总旋转是 $$q_2\otimes q_1$$，右边的旋转先作用。

Hamilton $$[w,x,y,z]$$ 到旋转矩阵：

$$
R(q)=\begin{bmatrix}
1-2(y^2+z^2)&2(xy-wz)&2(xz+wy)\\
2(xy+wz)&1-2(x^2+z^2)&2(yz-wx)\\
2(xz-wy)&2(yz+wx)&1-2(x^2+y^2)
\end{bmatrix}.
$$

从矩阵恢复四元数时，迹公式在 $$w\approx0$$（转角近 $$180^\circ$$）不稳定，应按最大对角元分支计算，或直接调用经过测试的库。

双覆盖的工程后果：相邻帧可能输出 $$q_{t+1}\approx-q_t$$，欧氏差很大，姿态却几乎没变。若 $$q_t^\top q_{t+1}<0$$，把后一帧取反，使序列留在同一半球。旋转角距离用

$$
\Delta\theta=2\cos^{-1}(|q_1^\top q_2|),
$$

绝对值去掉 $$q$$ 与 $$-q$$ 的差别。单位四元数没有欧拉角那种三参数奇异，但仍有单位约束、双覆盖，以及 $$180^\circ$$ 附近插值要选短弧。

归一化 $$q\leftarrow q/\|q\|$$ 用于积分和优化之后。范数长期明显偏离 $$1$$，通常是更新或时间步有问题，不能只靠最后一次归一化掩盖。

机体角速度 $$\omega$$ 在短时间 $$\Delta t$$ 内给出 $$\delta\phi=\omega\Delta t$$。增量四元数仍用半角；小角时

$$
\delta q\approx\begin{bmatrix}1\\ \tfrac12\delta\phi\end{bmatrix}.
$$

虚部是 $$\delta\phi/2$$，不是 $$\delta\phi$$。右乘更新 $$q\leftarrow q\otimes\delta q$$ 对应本约定下的机体系角速度。时间导数的一种写法是

$$
\dot q=\frac12 q\otimes\begin{bmatrix}0\\\omega\end{bmatrix}.
$$

若 $$q$$ 把机体系 B 的向量转到参考系 W，角速度的两个表达满足

$$
[0,\omega_W]=q\otimes[0,\omega_B]\otimes q^{-1}.
$$

两侧右乘 $$q$$，再代入上式，得到同一个姿态导数的两种写法。

$$
\dot q=\tfrac12[0,\omega_W]\otimes q
      =\tfrac12 q\otimes[0,\omega_B].
$$

系数来自同一个半角增量。把机体系角速度照抄到左边，通常会改变旋转轴。此处按 Hamilton 乘法、标量在前、主动旋转约定补算。[参阅四元数运动学](https://arxiv.org/abs/1711.02508)。

插值：先统一内积符号，再在四维单位球的短弧上做 SLERP，

$$
\Omega=\cos^{-1}(q_0^\top q_1),\qquad \operatorname{Slerp}=\frac{\sin((1-t)\Omega)}{\sin\Omega}q_0+\frac{\sin(t\Omega)}{\sin\Omega}q_1.
$$

$$\Omega$$ 接近 $$0$$ 时退回归一化线性插值。多个四元数的严格平均应在 $$SO(3)$$ 或切空间里定义；先统一符号再加权归一，只是近似。

优化不要做 $$q+\delta q$$。用三维 $$\delta\phi$$ 生成 $$\delta q$$，再右乘或左乘。四元数负责存储，旋转向量负责局部更新。

### $$SE(3)$$：旋转加平移

**定义**：

$$
SE(3)=\left\{\begin{bmatrix}R&t\\0&1\end{bmatrix}\mid R\in SO(3),\ t\in\mathbb{R}^3\right\}.
$$

平移 $$3$$ 自由度加旋转 $$3$$ 自由度，共 $$6$$。矩阵有 $$16$$ 个数，最后一行固定，旋转块还有正交约束。点的变换与平面相同：

$$
{}^A p={}^A R_B\,{}^B p+{}^A t_B,\qquad {}^A T_C={}^A T_B\,{}^B T_C,
$$

$$
R_{AC}=R_{AB}R_{BC},\qquad t_{AC}=t_{AB}+R_{AB}t_{BC}.
$$

$$t_{BC}$$ 在 $$B$$ 中，不能与 $$A$$ 中的 $$t_{AB}$$ 直接相加。

例：机体在世界系位于 $$[1,2,0]^\top$$，绕世界 $$z$$ 转 $$90^\circ$$；相机在机体前方 $$1\,\mathrm{m}$$ 且与机体同向。则

$$
{}^W t_C={}^W t_B+{}^W R_B\begin{bmatrix}1\\0\\0\end{bmatrix}=\begin{bmatrix}1\\3\\0\end{bmatrix}.
$$

局部前方变成世界 $$y$$ 方向。$$SE(3)$$ 不可交换，既因为 $$SO(3)$$ 不可交换，也因为前一段旋转改写后一段平移。

逆与相对位姿：

$$
T^{-1}=\begin{bmatrix}R^\top&-R^\top t\\0&1\end{bmatrix},\qquad {}^A T_B=({}^W T_A)^{-1}\,{}^W T_B,
$$

$$
{}^A R_B=({}^W R_A)^\top\,{}^W R_B.
$$

平移逆仍是 $$-R^\top t$$。里程计和位姿图约束的是相对位姿 $${}^{K_i}T_{K_j}$$，不是每帧单独的世界坐标。

内部可以存 $$T=(q,t)$$ 而不是整块 $$4\times4$$。组合为 $$q_{AC}=q_{AB}\otimes q_{BC}$$，$$t_{AC}=t_{AB}+R(q_{AB})t_{BC}$$。四元数只替换旋转块，群仍是 $$SE(3)$$。对偶四元数用八个数同时写旋转和平移，运动学里常见；本课程的估计与优化使用齐次矩阵、$$(q,t)$$ 和李代数。

### 指数、对数、扰动与伴随

$$\mathfrak{se}(3)$$ 的坐标按本章约定写成 $$\xi=[\rho^\top,\phi^\top]^\top$$，

$$
\xi^\wedge=\begin{bmatrix}\phi^\wedge&\rho\\0&0\end{bmatrix}.
$$

$$\rho$$ 是线速度部分，$$\phi$$ 是角速度部分，合称 twist。恒定 twist 在 $$\Delta t$$ 上的有限运动是 $$\operatorname{Exp}((\xi\Delta t)^\wedge)$$。

**课程使用的闭式**：

$$
\operatorname{Exp}(\xi)=\begin{bmatrix}R&J(\phi)\rho\\0&1\end{bmatrix},\qquad R=\operatorname{Exp}(\phi),
$$

$$
J(\phi)=I+\frac{1-\cos\theta}{\theta^2}\phi^\wedge+\frac{\theta-\sin\theta}{\theta^3}(\phi^\wedge)^2,\qquad \theta=\|\phi\|.
$$

这是 $$SO(3)$$ 的左 Jacobian。最终平移是 $$J(\phi)\rho$$，不是 $$\rho$$：前进同时转弯时，线速度方向在积分中一直变化，轨迹是空间中的圆弧一类曲线。$$\theta\to0$$ 时 $$J\to I$$。小角下 $$J(\phi)\approx I+\frac12\phi^\wedge$$，一阶最粗近似才是 $$\operatorname{Exp}(\xi^\wedge)\approx I+\xi^\wedge$$。

对数先取 $$\phi=\operatorname{Log}(R)$$，再

$$
\rho=J(\phi)^{-1}t,\qquad \operatorname{Log}(T)=\begin{bmatrix}J(\phi)^{-1}t\\\phi\end{bmatrix}.
$$

$$\theta\to0$$ 时 $$\rho\to t$$。测量 $$T_m$$ 与预测 $$T_p$$ 的误差

$$
e=\operatorname{Log}(T_m^{-1}T_p)\in\mathbb{R}^6
$$

才能写成 $$e^\top\Omega e$$。位姿图、光束法平差、ICP 和标定都使用这类切空间残差。

右扰动 $$T\operatorname{Exp}(\delta\xi)$$ 的增量在当前体系；左扰动 $$\operatorname{Exp}(\delta\xi)\,T$$ 的增量在参考系。同一小旋转对远处点的影响是杠杆：相机离旋转中心 $$1\,\mathrm{m}$$ 时，中心平移不变，相机原点仍有 $$\delta p\approx\delta\theta\times t$$。

伴随把 twist 或局部误差从 $$B$$ 变到 $$A$$。对平移在前的 $$\xi$$，

$$
\operatorname{Ad}_T=\begin{bmatrix}R&t^\wedge R\\0&R\end{bmatrix},\qquad \xi_A=\operatorname{Ad}_T\xi_B,
$$

$$
\omega_A=R\omega_B,\qquad v_A=Rv_B+t\times(R\omega_B).
$$

$$t^\wedge R$$ 表示：换参考原点后，角速度表现为附加线速度。若文献使用 $$[\phi^\top,\rho^\top]^\top$$，四个块的位置要跟着对调。协方差 $$P_A=\operatorname{Ad}_T P_B\operatorname{Ad}_T^\top$$。只把 $$P_{\rho\rho}$$ 和 $$P_{\phi\phi}$$ 各乘一次 $$R$$，会丢掉原点移动带来的耦合。细节和右扰动下的组合雅可比在不确定性一章。

外参小旋转误差作用在相机点上时，位置误差含 $$\delta p\approx-(Rp)^\wedge\delta\phi+\delta t$$。点越远，旋转标定误差被放得越大。视觉链 $${}^W T_C={}^W T_B\,{}^B T_C$$，视觉惯性链 $${}^W T_C={}^W T_I\,{}^I T_C$$。IMU 的角速度和加速度在 IMU 系，图像在相机系，中间每一步都要带着帧方向。

## 公式推导

### 四元数双覆盖

$$q$$ 对应转角 $$\theta$$。$$-q$$ 的逆是 $$-q^{-1}$$，于是

$$
(-q)\otimes p_q\otimes(-q)^{-1}=q\otimes p_q\otimes q^{-1}.
$$

两个负号相乘为 $$1$$。因此单位四元数到 $$SO(3)$$ 是二对一，优化和插值必须处理符号。

### 推导得到什么

存储用四个数，几何上每一种旋转有两个单位四元数。欧氏距离 $$\|q_1-q_2\|$$ 不能直接当旋转距离。

### 在 SLAM 中怎么用

姿态时间序列、SLERP 和四元数平均之前，先用内积符号把相邻四元数拉到同一半球。局部更新仍用三维 $$\delta\phi$$，避免在四维冗余方向上步进。

## 关键直觉

- 三个自由度可以有多种坐标：矩阵无奇异但冗余，欧拉角好读但有万向锁，旋转向量适合切空间，单位四元数适合存储和插值。
- 位姿组合里，平移一定先被前一段旋转改写。指数映射里的 $$\rho$$ 是瞬时平移成分，有限位移是 $$J(\phi)\rho$$。
- 左乘和右乘是两种坐标系里的增量。伴随负责在这两种描述之间搬误差，并带上杠杆项。

## 思考题

### 思考题 1

Pitch 为 $$90^\circ$$ 时万向锁，是不是机器人少了一个旋转自由度？

<details>
<summary>参考答案</summary>

不是。$$SO(3)$$ 上的朝向仍是三个自由度。失效的是 $$ZYX$$ 这组欧拉角：两根参数轴重合，roll 与 yaw 不能分开表示。换旋转矩阵、旋转向量或单位四元数，这个姿态仍然可表示。滤波状态若以欧拉角为全局坐标，要避开该奇异点，或改在切空间更新。

</details>

### 思考题 2

单位四元数优化时，为什么不用四个分量的普通增量？

<details>
<summary>参考答案</summary>

四个分量里有一个被 $$\|q\|=1$$ 约束掉，$$q+\delta q$$ 会离开球面，而且 $$q$$ 与 $$-q$$ 是同一旋转。应把三维 $$\delta\phi$$ 映成增量四元数再相乘，必要时再归一化。半角约定下，小增量的虚部是 $$\delta\phi/2$$。

</details>

### 思考题 3

为什么 $$\operatorname{Log}(T)$$ 的平移部分不是直接取 $$t$$？

<details>
<summary>参考答案</summary>

$$\operatorname{Exp}$$ 把瞬时 $$\rho$$ 积成有限平移 $$J(\phi)\rho$$。旋转和前进同时发生时，$$J(\phi)\neq I$$。对数要先用 $$J(\phi)^{-1}$$ 把 $$t$$ 变回 $$\rho$$。只有 $$\phi\to0$$ 时二者才重合。位姿残差若把 $$t$$ 和 $$\phi$$ 直接拼成六维向量，大转角下会和指数映射不一致。

</details>

## 本章小结

$$SO(3)$$ 是行列式为 $$1$$ 的三维旋转，三个自由度，不可交换。欧拉角会万向锁；旋转向量通过 Rodrigues / $$\operatorname{Exp}$$ 生成矩阵，用 $$\operatorname{Log}$$ 做局部误差；单位四元数用半角和双覆盖存储同一旋转。$$SE(3)$$ 的组合、求逆与平面同构，切空间是六维 twist，有限平移含左 Jacobian，换帧用伴随。状态留在群上，增量留在切空间。

## 相关笔记

- 上一章：[二维旋转与 SE(2)](se2.md)
- 约定：[坐标系约定与变换调试](transform-debugging.md)
- 下一主题：[SE(3) 上的位姿不确定性](pose-uncertainty.md)
- 来源：合并原「三维旋转与 SO(3)」「四元数」「三维位姿与 SE(3)」。指数闭式与左 Jacobian 沿用课堂给出的公式，未另行推导级数。角速度的左右乘关系按同页的共轭定义补算。

---

**换个故事再读**　[B03 · 一本书翻两次，为什么封面朝向变了？](../../journey/start/frames/book.md) · [B04 · 同一个姿态，四元数怎么会有两个写法？](../../journey/start/frames/quaternion.md)
