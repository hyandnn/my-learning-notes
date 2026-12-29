---
description: "轮子换成腿、手或旋翼，看看哪些推理能带走。最后回到日志、实验和整机成败。"
icon: book
---

# 卷八 · 换一副身体，回到真实世界

给车换上四条腿，再把水送一次。以前可以放心写进程序的假设，有几条经得起这个折腾？

**这一卷只读三篇**

- [V04 · 无人机想往前飞，为什么得先低头？](bodies/flight.md)
- [W01 · 相机每秒三十帧，为什么车看到的是半秒前？](software/latency.md)
- [X06 · 跑了两米，究竟是谁到了终点？](validation/stop.md)

## [V · 轮子以外的机器人](bodies/README.md)

换掉支撑方式、驱动方式或参与者，检验哪些假设仍成立。

- [V01 · 四条腿抬起一条，身体为什么要先挪一下？](bodies/balance.md)
- [V02 · 人明明在往前倒，怎么反而走起来了？](bodies/step.md)
- [V03 · 四足踩到高低不平的石头，谁多出一点力？](bodies/quadruped.md)
- [V04 · 无人机想往前飞，为什么得先低头？](bodies/flight.md)
- [V05 · 水下没有路标，潜航器怎么知道自己在漂？](bodies/water.md)
- [V06 · 两台车各走最短路，怎么谁都到不了？](bodies/fleet.md)
- [V07 · 把杯子递给人，什么时候才能松手？](bodies/handover.md)

## [W · 让整机准时运行](software/README.md)

看一帧图像怎样穿过软件和硬件，找出平均值藏起的故障。

- [W01 · 相机每秒三十帧，为什么车看到的是半秒前？](software/latency.md)
- [W02 · 一张图发给三个模块，谁在等谁？](software/ros.md)
- [W03 · 日志里看着是同一秒，回放怎么对不上？](software/clocks.md)
- [W04 · 模型快了两倍，整台车为什么只快一点？](software/budget.md)
- [W05 · 相机断了一秒，系统凭什么还显示正常？](software/watchdog.md)
- [W06 · 昨天还能复现，今天为什么找不到那次错误？](software/replay.md)

## [X · 仿真、验证与整机复盘](validation/README.md)

用不同证据回答“它真的学会了吗”和“它真的到了吗”。

- [X01 · 仿真器里的一万对物体，真的要一一检查吗？](validation/broadphase.md)
- [X02 · 小球怎么穿过了桌面？](validation/contact.md)
- [X03 · 录像上成功了，装回车上为什么反而失败？](validation/closed-loop.md)
- [X04 · 仿真里抓得很稳，到了真机杯子怎么总滑？](validation/transfer.md)
- [X05 · 多成功两次，值得换一套算法吗？](validation/test.md)
- [X06 · 跑了两米，究竟是谁到了终点？](validation/stop.md)
- [X07 · 从第一帧到松开杯子，哪一步最先错了？](validation/delivery.md)
- [X08 · 把整台机器人缩到一张纸上，你会留下什么？](validation/review.md)

## 桌边实验

把第一卷的三条刻度再画一遍。这回可以多装一个传感器。选哪一个，才能排除你最担心的一种错误？

<details>
<summary>先猜一下，再核对</summary>

若担心打滑，就观察车头与固定终点的相对位置。第二个同轴编码器有助于查计数故障，却未必能揭示同一处打滑。

</details>

[全书地图](../README.md)
