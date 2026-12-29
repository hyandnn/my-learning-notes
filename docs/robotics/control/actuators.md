---
title: 电机、减速器与编码器
description: 把直行速度换成电机转速、轮端力矩和可观测的编码器计数。
icon: book-open
course: Robotics
part: 运动控制
chapter: 1
chapter_type: lecture
status: organized
---

# 电机、减速器与编码器

小车以 0.40 m/s 直行，电机轴每秒要转多少弧度？先沿传动链算一遍，再用传感器读数反查。

## 从轮子算到电机

假设左右轮等大，平地纯滚动。车轮每转一圈，轮心前进一个周长。用车速 $$v$$ 除以轮半径 $$r$$，得到车轮角速度 $$\Omega$$。减速比 $$G=20$$ 表示电机转 20 圈，车轮才转一圈。于是

$$
\Omega=\frac{v}{r}=\frac{0.40}{0.05}=8\,\mathrm{rad/s},
\qquad \Omega_m=G\Omega=160\,\mathrm{rad/s}.
$$

减速器使车轮转得慢，能换来多大力矩？机械功率等于力矩乘角速度。设减速器正向传动效率为 $$\eta$$，在匀速驱动时，电机轴力矩 $$\tau_m$$ 与轮端力矩 $$\tau_w$$ 满足

$$
\tau_w\Omega=\eta\tau_m\Omega_m
\quad\Rightarrow\quad
\tau_w=\eta G\tau_m.
$$

## 力矩够不够

在简化的永磁直流电机模型中，忽略电机内部摩擦，匀速时取 $$\tau_m\approx K_t i$$。设力矩常数 $$K_t=0.02\,\mathrm{N\,m/A}$$，驱动器把电流 $$i$$ 限在 1 A 以内，$$\eta=0.8$$。若此转速下能达到限流值，每轮最多约有 $$0.8\times20\times0.02\times1=0.32\,\mathrm{N\,m}$$。若每轮都需要 0.40 N·m，这组条件下无法维持匀速。

还要检查电压。转得越快，反电动势越大，固定供电电压下留给绕组电阻的电压越少。上面的力矩上界因此可能达不到。换更大减速比时，也要重算达到同一车速所需的电机转速。

## 从计数反查轮速

增量编码器装在电机轴上。假设解码后每转有 $$C=200$$ 个有效计数，车轮一圈就有 $$GC=4000$$ 个。时间窗 $$\Delta t=0.020\,\mathrm s$$ 内，带方向的计数增量 $$\Delta n=102$$，于是平均轮速估计为

$$
\widehat\Omega=\frac{2\pi\Delta n}{GC\Delta t}
=\frac{2\pi\times102}{4000\times0.020}
\approx8.01\,\mathrm{rad/s}.
$$

一个计数就相当于约 0.079 rad/s。低速时，缩短时间窗会让相邻轮速读数跳得更明显。核对手册时应确认每圈给的是信号周期数还是解码后的计数，尤其要避免重复乘四。

## 自测

换成安装在车轮轴上的编码器，每轮一圈直接输出 4000 个计数。还要除以 20 吗？

<details>
<summary>参考答案</summary>

不用。直接把计数增量除以 4000 就得到轮子转过的圈数，再除一次减速比会低估轮速。两种安装方式都需要额外的纯滚动假设，才能从轮速推算车速。

</details>

## 参考来源

- Lynch、Park，[Modern Robotics §8.9 · Actuation, Gearing, and Friction](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-9-actuation-gearing-and-friction/)，减速比与功率关系。
- Iqbal，[An Electro-Mechanical System Model §1.4](https://eng.libretexts.org/Bookshelves/Industrial_and_Systems_Engineering/Introduction_to_Control_Systems_%28Iqbal%29/01%3A_Mathematical_Models_of_Physical_Systems/1.04%3A_An_Electro-Mechanical_System_Model)，直流电机的电流、转矩与反电动势。
- WPILib，[Encoders · Decoding Type](https://docs.wpilib.org/en/stable/docs/software/hardware-apis/sensors/encoders-software.html)，正交解码与每脉冲距离的定义。

[返回运动控制目录](README.md) · [下一课 · 轮速反馈与离散 PID](feedback.md)

---

**换个故事再读**　[N03 · 换个减速器，既有力又能跑得快吗？](../../journey/motion/dynamics/gears.md)
