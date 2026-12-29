---
title: Part III · 空间状态估计
description: 把位置与朝向放进坐标系，在已知地图里完成定位和扫描匹配。
icon: compass
---

# Part III · 空间状态估计

相机报告“前方两米有一根柱子”。要拿它校正车身位置，先回答两个问题。**谁的前方？地图上的哪根柱子？**

## 先把点放进正确的坐标系

- [坐标系与坐标变换](coordinate-frames.md)从同一点的多组坐标讲到变换的组合与求逆。
- [二维旋转与 SE(2)](se2.md)描述平面运动，再用[三维旋转、四元数与 SE(3)](se3.md)处理相机的六自由度位姿。
- [坐标系约定与变换调试](transform-debugging.md)用小测试检查方向、坐标轴和时间戳。

## 再把不确定性带过来

[Part II](../probabilistic/README.md) 里的高斯分布写在向量空间中。[位姿不确定性](pose-uncertainty.md)解释如何在切空间描述位姿误差，[运动模型与传感器观测模型](robot-motion-models.md)把轮速变成预测，再从位姿预测传感器读数。

## 最后再看匹配结果

- [已知地图定位与数据关联](localization.md)讨论多根相似柱子怎样影响位置判断。
- [扫描匹配与 ICP](scan-matching-icp.md)把对应关系换成点与局部平面。试着解释为什么走廊里点云贴得很齐，沿走廊方向的位置仍可能不准。

复算时先核对二维伴随的符号与四元数角速度的参考系。位姿误差重置须按实际选用的扰动约定推导。

[Part III 回顾与自测](summary.md) · [下一部分 · 建图与 SLAM](../mapping/README.md)
