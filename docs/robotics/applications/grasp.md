---
title: 两指抓取与摩擦
description: 用一个 1 kg 盒子算出夹持力下界，再判断这个结论能否推广到任意扰动。
icon: book-open
course: Robotics
part: 机器人操作
chapter: 2
chapter_type: lecture
status: organized
---

# 两指抓取与摩擦

取重力加速度约为 10 m/s²，托住一个 1 kg 的盒子需要向上提供约 10 N。改成从两侧夹，手指施力是水平的，盒子靠什么向上走？

## 先找接触点

从表面点出发，估计两个相对侧面的位置和法向。选一对高度相同、连线穿过质心的接触点。检查夹爪张开宽度、预抓取位置和接近方向，再检查逆运动学及[沿途碰撞](../planning/collision.md)。抬起后还要把盒子计入运动包络。

这里给二连杆的末端加一个独立定向的理想夹爪。若只有两个平面转动关节，到达目标点后一般已无多余自由度来指定朝向。

## 每个指尖需要多大力

假设左右两指对称夹住刚性盒子。每指向内施加法向力 $$N$$，水平力相消，向上的静摩擦力各为 $$f$$，单位均为牛顿。库仑摩擦近似给出 $$|f|\le\mu N$$，其中 $$\mu$$ 是无量纲静摩擦系数。实际静摩擦随负载变化，只有达到极限才取等号。

质量 $$m$$ 的盒子竖直向上加速，取向上为正，加速度为 $$a\ge0$$。由竖直方向的牛顿第二定律，

$$
2f-mg=ma
\quad\Rightarrow\quad f=\frac{m(g+a)}{2}
\quad\Rightarrow\quad N\ge\frac{m(g+a)}{2\mu}.
$$

取 $$m=1\,\mathrm{kg}$$、$$g\approx10\,\mathrm{m/s^2}$$、$$\mu=0.5$$。静止时每指需至少 10 N，向上加速度为 2 m/s² 时增到 12 N。若包装每侧最多承受 11 N，后一个动作在此模型下不可行。可以降低加速度或改用托底，再检查关节负载。

## 能抵住哪种扰动

上面只检验了竖直载荷。**力闭合**要求理想接触组合能抵抗任意方向的外力和力矩。两个三维点接触若只能传力，就无法抵抗绕两接触点连线的扭矩。现实中还有限力、材料形变和质心误差，算出的下界不能直接当作夹爪设定值。

## 自测

盒子静止，每指法向力 15 N，其他参数不变。此时每指摩擦力是 7.5 N 吗？

<details>
<summary>参考答案</summary>

7.5 N 是上限。两指对称承重，实际每指只需 5 N。若两指都向上提供 7.5 N，合力向上，便与静止假设矛盾。

</details>

## 核对与下一步

Lynch 与 Park《Modern Robotics》[§12.2.1 摩擦](https://modernrobotics.northwestern.edu/nu-gm-book-resource/12-2-1-friction/)和 [§12.2.3 力闭合](https://modernrobotics.northwestern.edu/nu-gm-book-resource/12-2-3-force-closure/)分别讨论接触力上限和可抵抗的扰动。

[返回机器人操作目录](README.md) · [下一课 · 柔顺放置与力控制](compliance.md)

---

**换个故事再读**　[R02 · 两根手指夹住了杯子，怎么还往下滑？](../../journey/action/grasp/slip.md)
