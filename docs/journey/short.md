---
description: "有十分钟，就挑一个最好奇的问题。"
icon: bookmark
---

# 随手读 · 24 个故事

给每一部分留一篇不需要前情的故事。一路跟读，可以用正文下方的“随手读下一站”跳过中间的推导。两条路线碰在一起时，直接点“接着读”。

## [卷一 · 小车醒了](start/README.md)

接单以后，车先往前蹭了半步，又退了回来。哪条消息能告诉我们，它究竟在犹豫什么？

- [A02 · 轮子走了两米，车怎么还差二十厘米？](start/system/drift.md)
- [B01 · 杯子在左边，是谁的左边？](start/frames/frames.md)
- [C02 · 手机放在桌上，加速度计为什么不读零？](start/sensors/accelerometer.md)

## [卷二 · 从像素到物体](perception/README.md)

杯沿上的红点明明圈对了，手指却戳向了后面的桌布。要追到错误发生的那一刻，先把左右两张照片摆在一起。

- [D03 · 换一只眼看，杯子怎么跳了？](perception/camera/stereo.md)
- [E03 · 认出一个杯子，知道该抓哪儿了吗？](perception/recognition/mask.md)
- [F01 · 直行时墙很平，转弯时为什么重影？](perception/fusion/timing.md)

## [卷三 · 我在哪里](location/README.md)

电梯门一开，眼前的走廊和楼下完全一样。屏幕上那个孤零零的蓝点，究竟藏起了几个别的答案？

- [G01 · 看见冰箱，就一定在厨房吗？](location/probability/fridge.md)
- [H04 · 两次位置读数，为什么隔得越近速度越难算？](location/filters/observability.md)
- [I01 · 隔壁那扇门和眼前这扇，到底是哪一扇？](location/localization/doors.md)

## [卷四 · 把世界画下来](mapping/README.md)

小车绕厨房走了一圈。充电座就在眼前，地图上却画了两个。该擦掉最后几笔，还是把整圈都重新描一遍？

- [J01 · 位置要靠地图，地图又要靠位置，第一步怎么办？](mapping/slam/first-map.md)
- [K04 · 绕一圈回到门口，谁来证明真的是这扇门？](mapping/backend/loop.md)
- [L02 · 激光打在椅背上，椅背后面算空吗？](mapping/maps/occupancy.md)

## [卷五 · 让身体听话](motion/README.md)

车停得离桌子越近，手反而越难够到杯子。等手指碰到了杯盖，再把杯子装满水，麻烦又变了一次。

- [M01 · 杯子推近了，机械臂怎么反而够不着了？](motion/kinematics/reach.md)
- [N01 · 同一杯水，拿远一点怎么更费劲？](motion/dynamics/torque.md)
- [O01 · 把油门固定住，车速为什么还在变？](motion/feedback/load.md)

## [卷六 · 从这里到那里](action/README.md)

端着杯子穿过窄门，半路遇见一只纸箱。等人来搬，还是倒回去绕路？到了桌边，谁知道杯子真的放稳了？

- [P01 · 门宽五十六厘米，四十厘米的车能偏多少？](action/planning/door.md)
- [Q02 · 箱子挡住路，还值得等二十秒吗？](action/navigation/wait.md)
- [R02 · 两根手指夹住了杯子，怎么还往下滑？](action/grasp/slip.md)

## [卷七 · 让经验改变动作](learning/README.md)

两段漂亮的示范，一段向左，一段向右。从它们学出来的第一台车，偏偏朝中间的箱子直冲过去。

- [S03 · 训练曲线降得很漂亮，换个房间怎么就坏了？](learning/training/split.md)
- [T01 · 左绕右绕都行，怎么学出一个直行？](learning/policy/imitation.md)
- [U03 · 知道把手在哪，就知道门该怎么开吗？](learning/embodied/affordance.md)

## [卷八 · 换一副身体，回到真实世界](field/README.md)

给车换上四条腿，再把水送一次。以前可以放心写进程序的假设，有几条经得起这个折腾？

- [V04 · 无人机想往前飞，为什么得先低头？](field/bodies/flight.md)
- [W01 · 相机每秒三十帧，为什么车看到的是半秒前？](field/software/latency.md)
- [X06 · 跑了两米，究竟是谁到了终点？](field/validation/stop.md)

[回到八卷导览](README.md)
