---
title: Learning-Based SLAM
description: 深度学习替代了什么，怎样把网络输出纳入概率估计？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 54
chapter_type: lecture
status: organized
tags: [slam, learning]
---

# Chapter 54：Learning-Based SLAM

## 本章目标

分清学习替代前端、关联还是优化本身，并把网络输出接回误差模型与几何验证。

## 本章位置

收束 Section 5.2。后续进入现代场景表示：[NeRF](neural-implicit-nerf.md) 与 [3DGS](gaussian-splatting.md)。

## 核心问题

学习可以改变观测与对应，但不能取消可观测性、误差建模和几何验证。

## 正文

### 深度学习究竟替代了什么？

传统 SLAM 从数据提取可解释的约束，再利用几何与概率模型估计状态。Learning-based SLAM 不一定端到端输出轨迹；常见做法是让网络学习难以手工设计的映射，再交给传统估计器。判断一个方案时，先问它学习的是 observation、motion model、association、optimizer，还是 map representation，而不是仅问是否用了 neural network。

| 学习模块 | 输出 | 下游角色 |
|---|---|---|
| 特征检测/描述 | 关键点、descriptor | 数据关联 |
| 深度估计 | Depth/disparity | 3D observation |
| 光流/匹配 | 像素对应、置信度 | 重投影约束 |
| 位姿回归 | 相对 pose | 初值或 motion factor |
| learned update | 残差修正、权重 | 迭代优化 |
| 场景表示 | 特征场或隐式函数 | 地图查询与渲染 |

### 将网络输出纳入概率估计

网络 $$f_\theta(I_t)$$ 给出观测 $$\hat z_t$$。我们可以构造 $$\hat z_t=h(x_t)+v_t$$，并为误差赋 covariance $$R_t$$，然后进行 EKF、因子图或其他估计。但训练 loss 最小化的输出不一定无偏，也不一定服从高斯分布。网络置信度需要实测校准。

假设网络预测一维深度 1.0 m、标准差 0.02 m，另一个独立传感器给出 1.1 m、标准差 0.05 m。线性高斯融合结果约为 1.014 m，标准差 0.019 m。若两者来自同一双目图像的不同后处理，则独立性不成立，直接融合会夸大信息量。

对可预测 aleatoric variance 的模型，可使用 Gaussian NLL：

$$\mathcal L=\tfrac12\left((z-\mu_\theta)^2/\sigma_\theta^2+\log\sigma_\theta^2\right).$$

第一项惩罚误差，第二项防止无限增大预测方差。即使 NLL 收敛，跨域条件下的 epistemic uncertainty 仍然可能很大。应结合校准集、OOD 检测、residual statistics 和 fallback。

### 学习式特征与数据关联

传统 ORB/SIFT 使用手工设计特征；SuperPoint 等方法学习检测和描述，SuperGlue 等方法学习匹配与上下文关系。匹配概率高不意味着几何正确。可以使用 epipolar constraint：

$$\tilde u_2^T F\tilde u_1=0,$$

以及 RANSAC、重投影误差和多视角一致性验证候选。重复纹理可能在网络和几何两侧都产生歧义，需要更强时间或全局证据。

回环检测同理：网络 descriptor 可用于检索候选，但不能仅根据相似度建立高权重 loop closure。先进行几何验证，再向图优化加入可控权重约束。

### 学习式优化：DROID-SLAM 的概念

DROID-SLAM（Teed 与 Deng，2021）是学习与几何优化结合的代表：网络根据多帧特征相关性迭代预测对应关系修正与权重，通过可微 dense bundle adjustment 更新 pose 和 depth。它并不是简单地把图像序列输入网络、直接回归一条轨迹。

可将这一类设计抽象为：

```text
图像特征 → 跨帧 correlation → learned residual update / weight
                    ↑                           ↓
             当前 pose/depth ← differentiable geometric solver
```

给定像素 $$u$$ 和当前深度、位姿，几何预测为 $$\hat u'=\pi(T_{21}\pi^{-1}(u,D(u)))$$。网络提供修正后的目标对应 $$u'^*$$，优化目标可抽象为

$$\min_{T,D}\sum_{ij,u}\|u'^*_{ij}(u)-\hat u'_{ij}(T,D,u)\|_{W_{ij,u}}^2.$$

这是教学用抽象，并非论文实现的完整公式。其价值在于网络学习观测与迭代规则，同时投影模型、位姿结构和多帧约束仍保持明确。

### 深度学习与可观测性

对于纯单目、无尺度先验的几何 SLAM，整体尺度不可由重投影唯一确定。单目深度网络能借助训练数据学到物体尺寸与场景统计，给出 metric scale 的先验；但这不代表真实尺度已经由当前图像几何严格观测到。换场景或摄像头后可能系统性偏差。

类似地，纯白墙缺少纹理，网络可以根据上下文预测匹配，但无法保证真实相对运动唯一。学习到的先验可以缩小候选，不等于消除信息缺失。

### 训练、推理与在线优化的边界

离线训练学习参数 $$\theta$$；在线 inference 得到观测或更新；SLAM 在线优化状态 $$x,m$$。有些方法在线也优化网络或局部特征地图参数，但这会产生算力、延迟与稳定性问题。部署时要分别记录 network version、model latency、几何优化耗时与状态更新时间。

典型失效包括光照域变化、相机内参改变、动态遮挡、过曝、重复纹理。故障处理可使用低质量观测拒绝、重定位、IMU/轮速短时维持、降低速度或回到保守模式。不能仅依靠网络 confidence 保证系统安全。

### 工程应用：双目输出如何进入避障

IGEV 等网络输出 disparity，几何后处理可以利用 $$Z=fB/d$$、梯度、深度连续性、平面一致性建立可靠的障碍候选。此处学习模块是观测生成器，后处理负责将观测转成任务约束。若对 depth edge 使用 Sobel，应区别真实遮挡边界、噪声和纹理相关伪影。通过帧间一致性、mask 与高度条件联合验证，比单纯堆叠阈值更容易形成可解释的质量模型。

## 本章小结

网络可以学习更好的观测、先验、关联和优化策略；几何与概率模型可以组织信息、保持物理一致性并表达不确定性。两者并不是非此即彼。

## 思考题

1. 网络输出 depth 与由相同 depth 计算的 point cloud 能作为两个独立观测融合吗？
2. 学习式特征在重复纹理场景中应如何防止错误回环？
3. 如果网络输出置信度很高但 innovation 很大，应如何区分网络失效与状态预测失效？

## 延伸阅读

- Teed & Deng, [DROID-SLAM](https://arxiv.org/abs/2108.10869), NeurIPS 2021。
- [SuperPoint](https://arxiv.org/abs/1712.07629)、[SuperGlue](https://arxiv.org/abs/1911.11763)：学习式特征及匹配。
- [IGEV-Stereo](https://arxiv.org/abs/2303.06615), CVPR 2023：迭代几何编码与双目匹配。

## 相关笔记

- 上一章：[Dynamic SLAM](dynamic-slam.md)
- 下一章：[Neural Implicit 与 NeRF](neural-implicit-nerf.md)

---

**换个故事再读**　[S08 · 网络给了一个深度，能直接塞进 SLAM 吗？](../../journey/learning/training/depth.md)
