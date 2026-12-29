---
description: "先理解成像和匹配，再问语义、几何、时间能否相互作证。"
icon: book
---

# 卷二 · 从像素到物体

杯沿上的红点明明圈对了，手指却戳向了后面的桌布。要追到错误发生的那一刻，先把左右两张照片摆在一起。

**这一卷只读三篇**

- [D03 · 换一只眼看，杯子怎么跳了？](camera/stereo.md)
- [E03 · 认出一个杯子，知道该抓哪儿了吗？](recognition/mask.md)
- [F01 · 直行时墙很平，转弯时为什么重影？](fusion/timing.md)

## [D · 相机里的远近](camera/README.md)

从一条视线开始，直到点落进三维空间。

- [D01 · 一张照片能看出杯子有多远吗？](camera/pinhole.md)
- [D02 · 明明是直的门框，照片里为什么弯了？](camera/distortion.md)
- [D03 · 换一只眼看，杯子怎么跳了？](camera/stereo.md)
- [D04 · 右图上有六根一样的栏杆，该对哪一根？](camera/correspondence.md)
- [D05 · 同一盏灯拍两次，能算出它的位置吗？](camera/triangulation.md)
- [D06 · 传送带一加速，箱子怎么拍成了斜的？](camera/shutter.md)

## [E · 认出眼前的东西](recognition/README.md)

把一团亮暗变成可跟踪、可拒绝的目标。

- [E01 · 关了大灯，杯沿还找得到吗？](recognition/edge.md)
- [E02 · 为什么能追住桌角，却追不住一条边？](recognition/flow.md)
- [E03 · 认出一个杯子，知道该抓哪儿了吗？](recognition/mask.md)
- [E04 · 检测分数有九成，十次能抓到九次吗？](recognition/calibration.md)
- [E05 · 人从柱子后面出来，还是刚才那个人吗？](recognition/tracking.md)
- [E06 · 杯子的轮廓分对了，点云为什么跑到桌后？](recognition/depth.md)

## [F · 把证据放到一起](fusion/README.md)

先问是不是同一时刻、同一位置，再讨论融合。

- [F01 · 直行时墙很平，转弯时为什么重影？](fusion/timing.md)
- [F02 · 相机看见的杯子，机械臂该去哪里找？](fusion/hand-eye.md)
- [F03 · 地上一片点，哪一片才是地面？](fusion/floor.md)
- [F04 · 去掉几个孤立点，为什么顺手删了椅子腿？](fusion/density.md)
- [F05 · 相机说有，雷达说没有，该听谁的？](fusion/evidence.md)
- [F06 · 再往旁边挪十厘米，能少猜一点吗？](fusion/viewpoint.md)

## 桌边实验

让杯子挡住桌布条纹，左右眼轮流闭上。找出只在一只眼里出现的一小块桌布。

<details>
<summary>先猜一下，再核对</summary>

两眼能看见的区域不同。若一块桌布只在左图出现，即使左图认得再准，也无法在右图找到同一块桌布的真实对应点。

</details>

接着读 [卷三 · 我在哪里](../location/README.md)　·　[全书地图](../README.md)
