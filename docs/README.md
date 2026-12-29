---
description: 一台小车绕屋一圈，明明回到了充电座，为什么地图上的两个位置还差半米？
icon: house
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: false
  outline:
    visible: false
  pagination:
    visible: false
  metadata:
    visible: false
  tags:
    visible: false
  actions:
    visible: false
  anchors:
    visible: false
---

# 机器人学习笔记

![双目小车走出房间，沿途观测地标并记录轨迹](.gitbook/assets/field-notes.webp)

## 从定位与建图开始

我是 Merci。这份笔记从我学 SLAM 时追问的几个问题写起。车轮转了多少圈？相机看到了什么？发现自己回到原点后，整段轨迹该怎么改？

<a href="slam/README.md" class="button primary">读 SLAM 主线</a> <a href="roadmap.md" class="button secondary">学过 SLAM，接着看什么？</a>

第一次读，可以先做一道[两米停车题](getting-started.md)。回来复习，可以直接查[原课号对照](slam/study-plan.md)或试做[回环与建图自测](slam/mapping/summary.md)。

## 有了地图，还能做什么？

下面是四组选读材料，按手头的问题挑一组就好。

<table data-view="cards">
  <thead>
    <tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr>
  </thead>
  <tbody>
    <tr><td><i class="fa-route"></i> <strong>导航</strong></td><td>门宽 56 厘米，车宽 40 厘米，车心偏一点还能过吗？</td><td><a href="robotics/planning/README.md">导航</a></td></tr>
    <tr><td><i class="fa-sliders"></i> <strong>运动控制</strong></td><td>转弯时外侧轮先到转速上限，怎样减速才不跑偏？</td><td><a href="robotics/control/README.md">运动控制</a></td></tr>
    <tr><td><i class="fa-hand"></i> <strong>机器人操作</strong></td><td>能看清架子上的杯子，夹爪就一定伸得进去吗？</td><td><a href="robotics/applications/README.md">机器人操作</a></td></tr>
    <tr><td><i class="fa-brain"></i> <strong>机器人学习</strong></td><td>模仿示范越来越像，为什么实际送达率没提高？</td><td><a href="robotics/autonomy/README.md">机器人学习</a></td></tr>
  </tbody>
</table>

## 动手与查阅

[找出停车、漏扫和取放中的故障](robotics/README.md) · [复现两米停车实验](robotics/delivery.md) · [查术语与公式](reference/README.md)

[关于笔记](about.md) · [更新记录](changelog.md) · [GitHub](https://github.com/hyandnn/my-learning-notes) · [个人网站](https://hyandnn.github.io/)
