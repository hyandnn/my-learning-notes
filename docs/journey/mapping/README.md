---
description: "从同时估计位姿和地标，到回环、后端和能回答任务问题的地图。"
icon: book
---

# 卷四 · 把世界画下来

小车绕厨房走了一圈。充电座就在眼前，地图上却画了两个。该擦掉最后几笔，还是把整圈都重新描一遍？

**这一卷只读三篇**

- [J01 · 位置要靠地图，地图又要靠位置，第一步怎么办？](slam/first-map.md)
- [K04 · 绕一圈回到门口，谁来证明真的是这扇门？](backend/loop.md)
- [L02 · 激光打在椅背上，椅背后面算空吗？](maps/occupancy.md)

## [J · 一边走一边建图](slam/README.md)

一盏灯在三张照片里出现，它能告诉我们什么？

- [J01 · 位置要靠地图，地图又要靠位置，第一步怎么办？](slam/first-map.md)
- [J02 · 三张照片里，怎么知道是同一盏灯？](slam/frontend.md)
- [J03 · 改了车的位置，地图里的灯为什么也跟着动？](slam/landmarks.md)
- [J04 · 整张地图平移三米，谁能发现？](slam/gauge.md)
- [J05 · 关了灯，惯导能替相机撑多久？](slam/inertial.md)
- [J06 · 一段楼梯走两次，哪条轨迹更好？](slam/metrics.md)

## [K · 把过去也改一遍](backend/README.md)

一段错误能否由整条路线合理分担？

- [K01 · 三把尺子三个数，怎样选一个都说得通的位置？](backend/least-squares.md)
- [K02 · 照片没变，为什么可以同时挪相机和路灯？](backend/ba.md)
- [K03 · 为什么一条观测能牵动好几个未知量？](backend/factors.md)
- [K04 · 绕一圈回到门口，谁来证明真的是这扇门？](backend/loop.md)
- [K05 · 走廊接上了，为什么整栋楼都弯了？](backend/graph.md)
- [K06 · 前端还在跑，后端已经慢了三秒怎么办？](backend/pipeline.md)

## [L · 地图要回答的问题](maps/README.md)

同一间屋子，导航、抓取和重建需要的地图各不相同。

- [L01 · 给朋友指路，为什么不必画出每块地砖？](maps/query.md)
- [L02 · 激光打在椅背上，椅背后面算空吗？](maps/occupancy.md)
- [L03 · 知道墙在哪，怎么还答不出离墙多远？](maps/distance.md)
- [L04 · 多拍了十帧，杯沿怎么变成两层？](maps/dense.md)
- [L05 · 地图上写了杯子，明天还能找到同一只吗？](maps/semantic.md)
- [L06 · 椅子被人搬走，旧地图该什么时候忘记？](maps/change.md)
- [L07 · 照片能合成得很像，为什么还量不准桌沿？](maps/nerf.md)
- [L08 · 把房间画成一团团椭球，转头时为什么还像真的？](maps/splats.md)
- [L09 · 一边拍一边改场景，跟踪错了会发生什么？](maps/neural.md)

## 桌边实验

画一个没有合拢的方形路线。若最后一扇门真是第一扇，哪几段该改？若认错了门，地图会怎样？

<details>
<summary>先猜一下，再核对</summary>

先验证两扇门能否对应。确认后按各段约束与不确定性共同修正。认错了门，强行闭合反而会把原本正确的走廊拉弯。

</details>

接着读 [卷五 · 让身体听话](../motion/README.md)　·　[全书地图](../README.md)
