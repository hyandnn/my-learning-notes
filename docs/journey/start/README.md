---
description: "跟送物车走出第一米。分清世界里发生的事、机器测到的数和程序相信的事。"
icon: book
---

# 卷一 · 小车醒了

接单以后，车先往前蹭了半步，又退了回来。哪条消息能告诉我们，它究竟在犹豫什么？

**这一卷只读三篇**

- [A02 · 轮子走了两米，车怎么还差二十厘米？](system/drift.md)
- [B01 · 杯子在左边，是谁的左边？](frames/frames.md)
- [C02 · 手机放在桌上，加速度计为什么不读零？](sensors/accelerometer.md)

## [A · 一条指令的旅行](system/README.md)

从按下出发键到第一次停车，认识整台机器。

- [A01 · 送杯水这件小事，车上谁在忙？](system/instruction.md)
- [A02 · 轮子走了两米，车怎么还差二十厘米？](system/drift.md)
- [A03 · 坐在熟悉的走廊里，车怎么认出了两个自己？](system/hypotheses.md)
- [A04 · 我只告诉你车在哪里，够你接手开吗？](system/state.md)
- [A05 · 把一台真车画成一个点，究竟删掉了什么？](system/model.md)

## [B · 把空间说清楚](frames/README.md)

同一只杯子，站在三个地方量。

- [B01 · 杯子在左边，是谁的左边？](frames/frames.md)
- [B02 · 先走一步再左转，和先左转再走一样吗？](frames/order.md)
- [B03 · 一本书翻两次，为什么封面朝向变了？](frames/book.md)
- [B04 · 同一个姿态，四元数怎么会有两个写法？](frames/quaternion.md)
- [B05 · 地图没动，墙为什么跟着相机跑？](frames/debug.md)

## [C · 传感器各自知道什么](sensors/README.md)

听一听不同传感器对同一段路的叙述。

- [C01 · 车一拐弯，左右轮为什么要吵架？](sensors/wheels.md)
- [C02 · 手机放在桌上，加速度计为什么不读零？](sensors/accelerometer.md)
- [C03 · 车停了一分钟，陀螺仪怎么还在转？](sensors/gyro.md)
- [C04 · 激光穿过了玻璃，还是根本没看见它？](sensors/glass.md)
- [C05 · 卫星信号很强，位置怎么落在街对面？](sensors/satellite.md)
- [C06 · 夹爪闭合了，谁知道手里有没有东西？](sensors/touch.md)

## 桌边实验

在纸上画三条刻度。车轮走了 2 米，车身只走了 1.8 米，车上的程序会在哪一格画句号？

<details>
<summary>先猜一下，再核对</summary>

轮式里程计会把车画在 2 米处。只凭轮程，它区分不了纯滚动和打滑。让这三条刻度在最后一卷再碰面。

</details>

接着读 [卷二 · 从像素到物体](../perception/README.md)　·　[全书地图](../README.md)
