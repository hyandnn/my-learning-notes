---
description: "从厨房里的冰箱开始，一直走到机器人被人抱走、不得不重新定位。"
icon: book
---

# 卷三 · 我在哪里

电梯门一开，眼前的走廊和楼下完全一样。屏幕上那个孤零零的蓝点，究竟藏起了几个别的答案？

**这一卷只读三篇**

- [G01 · 看见冰箱，就一定在厨房吗？](probability/fridge.md)
- [H04 · 两次位置读数，为什么隔得越近速度越难算？](filters/observability.md)
- [I01 · 隔壁那扇门和眼前这扇，到底是哪一扇？](localization/doors.md)

## [G · 相信一次观测的理由](probability/README.md)

用能数出来的次数建立概率直觉。

- [G01 · 看见冰箱，就一定在厨房吗？](probability/fridge.md)
- [G02 · 知道得更多，为什么反而更拿不准？](probability/entropy.md)
- [G03 · 只报一个平均位置，会把车报到墙里吗？](probability/average.md)
- [G04 · 定位时画的椭圆，为什么是斜的？](probability/covariance.md)
- [G05 · 墙离我一米，究竟约束了哪个方向？](probability/constraint.md)
- [G06 · 一米的偏差，有时该扔，有时该留？](probability/gate.md)
- [G07 · 同一帧图像转发两次，车会更确定吗？](probability/duplicates.md)

## [H · 预测与校正](filters/README.md)

先用一条直路算清一次更新，再决定用哪种滤波器。

- [H01 · 车说走了十米，门牌说九米，该往哪边改？](filters/predict.md)
- [H02 · 昨天的位置，今天还能直接拿来用吗？](filters/bayes.md)
- [H03 · 一份读数该占几成？](filters/gain.md)
- [H04 · 两次位置读数，为什么隔得越近速度越难算？](filters/observability.md)
- [H05 · 只量位置，滤波器怎么把速度也改了？](filters/velocity.md)
- [H06 · 拐一个小弯，误差会指向哪里？](filters/jacobian.md)
- [H07 · 把弯路当直路，能走多远？](filters/ekf.md)
- [H08 · 把几个代表点送过弯道，会更准吗？](filters/ukf.md)
- [H09 · 两个房间都说得通，为什么要养一群粒子？](filters/particles.md)

## [I · 拿着地图找自己](localization/README.md)

先给车一张可用的地图，暂时不用建图。

- [I01 · 隔壁那扇门和眼前这扇，到底是哪一扇？](localization/doors.md)
- [I02 · 轮子、陀螺和墙距，谁负责往前推？](localization/models.md)
- [I03 · 两片点云怎样一点点贴在一起？](localization/icp.md)
- [I04 · 车头只歪了一点，远处路标怎么偏那么远？](localization/pose.md)
- [I05 · 电梯门一开，车被抱到了另一层怎么办？](localization/lost.md)

## 桌边实验

只在纸上保留两个候选房间。每来一条消息就改一次票数，最后故意把同一条消息再发一遍。

<details>
<summary>先猜一下，再核对</summary>

重发照片没有新增独立证据。如果把它当独立观测再乘一次似然，置信度会被人为拉高。

</details>

接着读 [卷四 · 把世界画下来](../mapping/README.md)　·　[全书地图](../README.md)
