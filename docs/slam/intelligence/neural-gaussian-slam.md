---
title: Neural 与 Gaussian Splatting SLAM
description: 可微观测怎样支持跟踪、建图与回环，何时值得引入？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 57
chapter_type: lecture
status: organized
tags: [slam, neural-slam, 3dgs]
---

# Chapter 57：Neural 与 Gaussian Splatting SLAM

## 本章目标

把神经/高斯场景表示接回 SLAM 的跟踪、建图、回环与评价标准。

## 本章位置

收束 Section 5.3。随后进入 [World Model](world-model.md) 与具身智能。

## 核心问题

可微渲染提供观测残差；渲染好看不等于定位可靠或障碍地图安全。

## 正文

### 将场景表示接回 SLAM

Ch.55–56 的原始场景重建通常假设相机 pose 已知，而 SLAM 同时需要估计 pose 和 map。可微渲染提供了新的观测模型：给定场景参数 $$\theta$$ 与相机状态 $$T_t$$，直接预测观测 $$\hat I_t=\mathcal R(\theta,T_t)$$。如果有深度，也可预测 $$\hat D_t$$。这与传统 landmark reprojection 相同，都是从状态预测观测，但 residual 的组织方式不同。

$$\min_{T_{0:t},\theta}\sum_{k,u}w^I_{ku}\rho_I(\|I_k(u)-\hat I_k(u)\|)+w^D_{ku}\rho_D(|D_k(u)-\hat D_k(u)|)+\mathcal L_{prior}.$$

此式为教学抽象：权重、可见性、残差形式随系统变化。$$\mathcal L_{prior}$$ 可包含里程计、IMU、几何和地图 regularization。没有可靠深度时，不能把预测深度当独立真实监督。

### Tracking 与 Mapping 的交替优化

同时更新所有状态代价很高，而且初期地图与位姿都不可靠。常见系统在不同频率执行两类任务：

```text
当前帧 + motion prior → Tracking：固定地图，更新当前 pose
                               ↓
                  是否新增关键帧 / 新区域？
                               ↓
                     Mapping：更新地图参数
                               ↓
           局部联合优化、关键帧管理、全局一致性维护
```

Tracking 在局部已知地图中寻找解释当前图像的 pose；Mapping 用新观测补充和修正场景。加入 pose 初值、可见性 mask 与 robust residual 有助于减少错误匹配。跟踪失败时应暂停向长期地图融合，而不是把错误位姿产生的观测强行写入地图。

### 可微渲染怎样优化 pose？

令 $$T(\delta\xi)=\exp(\delta\xi^\wedge)T$$ 表示左扰动，残差 $$r=I-\mathcal R(\theta,T)$$。局部线性化为 $$r(\delta\xi)\approx r_0+J\delta\xi$$。Gauss–Newton 形式为

$$(J^TWJ)\delta\xi=-J^TWr_0.$$

实际系统也可以使用梯度优化器。Jacobian 链路包括 pose 扰动、相机投影、可见性与渲染颜色。遮挡边界、深度排序变化、弱纹理会使梯度不稳定。若 Hessian 近奇异，则沿某些方向缺少信息，不应仅通过增加迭代次数强行求解。

例如正对纯白墙，水平平移几乎不改变颜色预测，即使渲染 loss 很小，位姿也可能很不准确。深度可以提供法向约束，但仍可能缺少沿墙方向的几何信息。

### 代表性系统如何理解

| 系统 | 代表性设计 | 学习重点 |
|---|---|---|
| iMAP（2021） | 在线优化隐式神经场并跟踪相机 | 网络作为地图状态 |
| NICE-SLAM（2022） | 分层局部特征网格与隐式解码 | 局部更新与场景扩展 |
| Gaussian Splatting SLAM（2024） | 高斯表示与可微渲染用于视觉跟踪建图 | 显式场景与位姿梯度 |
| SplaTAM（2024） | RGB-D 高斯地图在线 tracking/mapping | 利用深度与可见性维护地图 |

它们并不是相同算法的不同名称，所用传感器、初始化、参数化、损失及全局一致性设计各不相同。阅读论文时先辨认输入、状态、观测模型、更新变量和计算预算，而非单看结果图片。

### 回环、重定位与长时地图管理

纯 photometric local tracking 往往难以解决大范围漂移。可用传统 place recognition 产生候选、几何验证建立回环，再优化 keyframe/submap pose。关键问题是：轨迹被修正后，场景参数如何迁移？

显式 Gaussian 可以按所属子地图变换中心及形状：$$\mu'=R\mu+t,\Sigma'=R\Sigma R^T$$。如果 Gaussian 被多帧观测共同优化，单个刚体变换未必足以消除局部形变。隐式全局网络不易直接拆分，需要子地图参数化、重优化或形变映射。回环的必要性并未因现代渲染技术消失。

还应区分 map expansion（新区域）和 map correction（旧区域冲突），并处理动态物体造成的 ghosting。直接让优化器拟合所有冲突图像可能让外观参数吸收几何或动态误差。

### 如何评价一个神经 SLAM 系统？

- 定位：ATE、RPE、失跟比例、重定位时间；单目尺度对齐方式需明确。
- 地图几何：深度误差、表面 accuracy/completeness、未观测空间处理。
- 渲染：PSNR（$$10\log_{10}(MAX^2/MSE)$$）、SSIM、LPIPS；应明确训练视角与留出视角。
- 在线资源：端到端延迟、tracking/mapping 各自耗时、内存峰值与长时地图增长。
- 任务：障碍查询、导航成功率、失效恢复；视觉指标不能替代物理任务指标。

### 工程判断：何时值得引入？

如果目标是低成本清扫覆盖和局部避障，神经场未必是性价比最高的地图。若目标包括长期视觉重定位、交互式场景查询、新视角预测或丰富的外观理解，它们有较大价值。可以将神经地图作为低频、非安全关键模块，与成熟的实时几何估计及局部避障并存。部署前要比较同样传感器、算力与任务下的基线，不以技术新旧直接下结论。

## 本章小结

神经 SLAM 的实质是将可学习场景表示纳入联合状态估计。核心难题依旧是观测关联、可观测性、鲁棒性、回环和资源约束。

## 思考题

1. 为什么原始 NeRF 或 3DGS 本身不等于 SLAM？
2. pose 与地图同时优化时可能出现哪些互相补偿的错误？
3. 如何让神经地图和传统 occupancy map 共享一致的坐标参考而不重复计入观测信息？

## 延伸阅读

- [iMAP](https://arxiv.org/abs/2103.12352), ICCV 2021。
- [NICE-SLAM](https://arxiv.org/abs/2112.12130), CVPR 2022。
- Matsuki et al., [Gaussian Splatting SLAM](https://arxiv.org/abs/2312.06741), CVPR 2024。
- Keetha et al., [SplaTAM](https://arxiv.org/abs/2312.02126), CVPR 2024。
- [How NeRFs and 3D Gaussian Splatting are Reshaping SLAM: a Survey](https://arxiv.org/abs/2402.13255)：按表示与跟踪建图设计比较。

## 相关笔记

- 上一章：[3D Gaussian Splatting](gaussian-splatting.md)
- 下一章：[World Model](world-model.md)

---

**换个故事再读**　[L09 · 一边拍一边改场景，跟踪错了会发生什么？](../../journey/mapping/maps/neural.md)
