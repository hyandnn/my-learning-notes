---
description: 轮子、相机、地图和一只杯子。跟一台送水车读懂机器人。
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

## 机器人技术简报

[今日简报 · 12 月 30 日](briefings/2026-12/2026-12-30.md)　·　[按月回看](briefings/README.md)

## 一杯水的旅程

车到了，机械臂却够不着杯子。让车再往前挪一点，手反而够得更吃力了。接下来，[你会让车往哪边开？](journey/motion/kinematics/reach.md)

<a href="journey/README.md" class="button primary">八卷导览</a> <a href="journey/short.md" class="button secondary">随手读一篇</a>

<table data-card-size="large" data-view="cards">
  <thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead>
  <tbody>
    <tr><td><strong>一条指令的旅行</strong></td><td>轮子走了两米，车怎么还差二十厘米？</td><td><a href="journey/start/system/drift.md">一条指令的旅行</a></td></tr>
    <tr><td><strong>相机里的远近</strong></td><td>换一只眼看，杯子怎么跳了？</td><td><a href="journey/perception/camera/stereo.md">相机里的远近</a></td></tr>
    <tr><td><strong>相信一次观测的理由</strong></td><td>看见冰箱，就一定在厨房吗？</td><td><a href="journey/location/probability/fridge.md">相信一次观测的理由</a></td></tr>
    <tr><td><strong>关节和末端</strong></td><td>杯子推近了，机械臂怎么反而够不着了？</td><td><a href="journey/motion/kinematics/reach.md">关节和末端</a></td></tr>
    <tr><td><strong>从示范和试错学动作</strong></td><td>左绕右绕都行，怎么学出一个直行？</td><td><a href="journey/learning/policy/imitation.md">从示范和试错学动作</a></td></tr>
    <tr><td><strong>仿真、验证与整机复盘</strong></td><td>小球怎么穿过了桌面？</td><td><a href="journey/field/validation/contact.md">仿真、验证与整机复盘</a></td></tr>
  </tbody>
</table>

## 从定位与建图开始

我是 Merci。这份笔记从我学 SLAM 时追问的几个问题写起。车轮转了多少圈？相机看到了什么？发现自己回到原点后，整段轨迹该怎么改？

<a href="slam/README.md" class="button primary">读 SLAM 主线</a> <a href="roadmap.md" class="button secondary">SLAM 之后读什么</a>

初读先试[两米停车题](getting-started.md)。复习时，查[原课号对照](slam/study-plan.md)或做[建图自测](slam/mapping/summary.md)。

## 四个选读专题

从小车穿门到机械臂取物，挑一个想弄明白的问题。

<table data-card-size="large" data-view="cards">
  <thead>
    <tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr>
  </thead>
  <tbody>
    <tr><td><i class="fa-route"></i><strong> 导航</strong></td><td>门宽 56 厘米，车宽 40 厘米，车心偏一点还能过吗？</td><td><a href="robotics/planning/README.md">导航</a></td></tr>
    <tr><td><i class="fa-sliders"></i><strong> 运动控制</strong></td><td>转弯时外侧轮先到转速上限，怎样减速才不跑偏？</td><td><a href="robotics/control/README.md">运动控制</a></td></tr>
    <tr><td><i class="fa-hand"></i><strong> 机器人操作</strong></td><td>能看清架子上的杯子，夹爪就一定伸得进去吗？</td><td><a href="robotics/applications/README.md">机器人操作</a></td></tr>
    <tr><td><i class="fa-brain"></i><strong> 机器人学习</strong></td><td>模仿示范越来越像，为什么实际送达率没提高？</td><td><a href="robotics/autonomy/README.md">机器人学习</a></td></tr>
  </tbody>
</table>

## 动手与查阅

[找出停车、漏扫和取放中的故障](robotics/README.md) · [复现两米停车实验](robotics/delivery.md) · [查术语与公式](reference/README.md)

[关于笔记](about.md) · [更新记录](changelog.md) · [GitHub](https://github.com/hyandnn/my-learning-notes) · [个人网站](https://hyandnn.github.io/)
