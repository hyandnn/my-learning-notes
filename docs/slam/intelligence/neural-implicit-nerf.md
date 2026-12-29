---
title: Neural Implicit Representation 与 NeRF
description: 隐式场如何表示场景，体渲染怎样把观测接回参数？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 55
chapter_type: lecture
status: organized
tags: [slam, nerf, neural-field]
---

# Chapter 55：Neural Implicit Representation 与 NeRF

## 本章目标

理解连续场景函数、辐射场与 volume rendering，并判断它对机器人的价值边界。

## 本章位置

进入 Section 5.3。显式地图见 [49–51](map-representation.md)；可微光栅化见 [3DGS](gaussian-splatting.md)。

## 核心问题

地图状态可以是场参数；渲染把「视角下应看到什么」变成可优化观测模型。

## 正文

### 从离散地图到连续函数

Voxel map 在预设网格中存储值，神经场则使用参数化函数查询空间：$$f_\theta(\mathbf p)\mapsto$$ 距离、密度、颜色、语义或特征。函数可以用 MLP、特征网格加解码器等实现。连续查询不意味着无限真实分辨率：模型容量、输入编码、训练视角及传感器噪声仍限制能够恢复的细节。

例如 Neural SDF 预测有符号距离 $$d_\theta(\mathbf p)$$，零水平集定义表面；常见 Eikonal regularization 为 $$\mathcal L_{eik}=\mathbb E[(\|\nabla d_\theta\|-1)^2]$$，鼓励局部满足距离函数性质，但不能保证全空间真实几何。

### NeRF 的状态是什么？

原始 NeRF（Mildenhall 等，2020）用网络表示静态场景的辐射场：

$$f_\theta(\mathbf x,\mathbf d)=(\sigma(\mathbf x),\mathbf c(\mathbf x,\mathbf d)).$$

$$\mathbf x$$ 是空间位置，$$\mathbf d$$ 是观察方向，$$\sigma\ge0$$ 为体密度，$$\mathbf c$$ 为颜色。密度在原始模型中不依赖方向，颜色可依赖方向以描述视角变化。密度不是 Occupancy Grid 的占据概率，也不是严格 SDF。

相机某像素对应世界系射线 $$\mathbf r(t)=\mathbf o+t\mathbf d$$（$$\mathbf d$$ 取单位方向）。给定相机位姿、内参及场景函数，可以沿射线预测像素颜色。

### Volume Rendering 的推导与直觉

透射率 $$T(t)$$ 表示从近端 $$t_n$$ 传播到 $$t$$ 时尚未被密度吸收的比例。对于连续吸收模型，$$dT/dt=-\sigma(\mathbf r(t))T(t)$$，所以

$$T(t)=\exp\left(-\int_{t_n}^{t}\sigma(\mathbf r(s))ds\right).$$

射线颜色为

$$\hat C(\mathbf r)=\int_{t_n}^{t_f}T(t)\sigma(\mathbf r(t))\mathbf c(\mathbf r(t),\mathbf d)dt+T(t_f)C_{bg}.$$

将射线分成采样区间 $$\delta_i$$，并近似每段密度不变：

$$\alpha_i=1-e^{-\sigma_i\delta_i},\quad T_i=\prod_{j<i}(1-\alpha_j),\quad w_i=T_i\alpha_i.$$

$$\hat C=\sum_iw_i\mathbf c_i+\left(1-\sum_iw_i\right)C_{bg}.$$

例：前层红色 $$\alpha_1=0.6$$，后层蓝色 $$\alpha_2=0.5$$，黑背景。权重分别 0.6 与 0.2，剩余透射率 0.2；最终 RGB 为 $$(0.6,0,0.2)$$。这解释了为何后面的物体会受前层遮挡，也为下一章 Gaussian compositing 建立共同基础。

### 从渲染到场景估计

NeRF 训练通常已知多张图像的相机参数与 pose，最小化预测颜色与真实颜色差：

$$\min_\theta\sum_{k,u}\|I_k(u)-\hat C_\theta(r_{ku})\|^2.$$

通过可微渲染，像素 residual 可以反向传播到场景参数。多视角几何一致性间接约束密度，但仅靠颜色重建存在歧义：不同密度和颜色配置可能产生相近图像。若加入深度监督，可以增强米制几何约束。

常见深度渲染量为 $$\hat D=\sum_i w_it_i$$；若需要在有效命中条件下的期望距离，可除以 $$\sum_iw_i$$。两种定义不同，背景、低 opacity 和 ray parameter 的米制约定都需要明确。渲染深度未必等于传感器的 first return。

### Positional Encoding 与效率

普通 MLP 往往较难拟合高频细节。原始 NeRF 使用类似 $$\gamma(x)=[\sin(2^k\pi x),\cos(2^k\pi x)]_{k=0}^{L-1}$$ 的位置编码。后续 hash-grid encoding、局部特征网格和空空间跳过等设计旨在提升训练与查询效率。它们可组合使用；神经场不必等于一张纯 MLP 参数表。

计算瓶颈包括每像素的多次射线采样、网络查询、训练反传、场景规模扩展。稀疏结构能够降低空空间开销，但没有可靠观测的空间不能直接当作已知自由空间。

### 对机器人有什么价值？

| 场景表示 | 地图预测观测 | 常见任务 |
|---|---|---|
| TSDF | Raycast depth / normal | 几何对齐与表面重建 |
| NeRF | RGB、可选渲染深度 | 新视角合成、视觉约束 |
| Neural SDF | 距离场、表面或渲染 | 几何查询、重建 |

NeRF 可以生成当前位姿的预测图像 $$\hat I(\theta,T)$$，从而定义 photometric residual，并通过优化 pose 实现定位。原始 NeRF 本身并非 SLAM，它通常依赖事先已知的相机位姿，在线跟踪和全局一致性需额外设计（Ch.57）。

在避障中，一个渲染得很好的场景可能仍存在「漂浮密度」、错误深度或未观测空间。对导航需要另建可靠几何/占据层，明确 unknown，不能把视觉真实感作为安全指标。

## 本章小结

静态假设、视角覆盖不足、光照变化、透明或镜面、动态物体都会改变从图像推断几何的可靠性。学习场的压缩能力并不等于能够自动恢复真实的物理状态。

## 思考题

1. 为什么 NeRF 的密度 $$\sigma$$ 不能直接视为体素占据概率？它和 $$\alpha$$ 有何关系？
2. 一张新视角图片很逼真，是否说明对应的 depth 一定准确？
3. 如果相机位姿存在系统性偏差，训练场景参数会如何吸收这部分误差？

## 延伸阅读

- Mildenhall et al., [NeRF](https://arxiv.org/abs/2003.08934), ECCV 2020：重点阅读 radiance field 和 volume rendering。
- Müller et al., [Instant Neural Graphics Primitives](https://arxiv.org/abs/2201.05989), SIGGRAPH 2022：多分辨率 hash encoding。
- Yariv et al., [VolSDF](https://arxiv.org/abs/2106.12052), NeurIPS 2021：结合 SDF 与体渲染。

## 相关笔记

- 上一章：[Learning-Based SLAM](learning-based-slam.md)
- 下一章：[3D Gaussian Splatting](gaussian-splatting.md)

---

**换个故事再读**　[L07 · 照片能合成得很像，为什么还量不准桌沿？](../../journey/mapping/maps/nerf.md)
