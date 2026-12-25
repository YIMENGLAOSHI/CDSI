# CDSI 术语表

本文档整合四份材料中出现的术语、缩写和关键概念，按领域分组。若同一术语在不同材料中含义或表述冲突，以「⚠️ 多版本」标注并列出各版本差异。

## 项目定位

| 术语 | 全称 / 定义 | 出处 |
|------|-------------|------|
| **CDSI** | Constraint-Driven Self-Organizing Intelligence，约束驱动自组织智能 | Lab 原型 README / TECHNICAL_REVIEW |
| **PRC** | Physical Reservoir Computing，物理储备池计算 | 综述文献 / Lab / HTML |
| **MNN** | Mechanical Neural Network，机械神经网络（可调刚度/预张力的可训练物理基底） | 对话存档 / HTML |
| **GNN** | Graph Neural Network，图神经网络（将索网视为图做消息传递） | 对话存档 |
| **LCP** | Linear Complementarity Problem，线性互补问题（单边约束/接触的可微求解） | HTML |
| **SINDy** | Sparse Identification of Nonlinear Dynamics，稀疏非线性动力学识别 | HTML |
| **Pebble Game** | 2D 刚性渗流判定算法（Jacobs & Thorpe） | HTML / 对话存档 |
| **CI** | Covariance Intersection，协方差交叉融合（Julier-Uhlmann，未知相关时的保守融合） | DOCX 复核报告 |
| **FEM** | Finite Element Method，有限元法 | 通用 |
| **FBG** | Fiber Bragg Grating，光纤布拉格光栅（测索张力） | 对话存档 |
| **DIC** | Digital Image Correlation，数字图像相关（全场位移） | 对话存档 |
| **IMU** | Inertial Measurement Unit，惯性测量单元 | 对话存档 |
| **MPC** | Model Predictive Control，模型预测控制 | 对话存档 |
| **RL** | Reinforcement Learning，强化学习 | 对话存档 |
| **PINN** | Physics-Informed Neural Network，物理信息神经网络 | 对话存档 |

## 几何与拓扑

| 术语 | 定义 | 备注 |
|------|------|------|
| **k, r, n** | 分形环层级的分支数、尺度比、层数；默认 k=3, r=0.46 | fractal_net.py 原始参数 |
| **相似维数 d_f** | d_f = ln(k)/ln(1/r)；也称盒维数，非 Hausdorff 维数 | DOCX 指出概念混淆 |
| **收敛判据** | 无限层级边界总长收敛 ⟺ k·r < 1 ⟺ d_f < 1 | Lab README / ERROR_LOG |
| **sibling_overlap** | 仅检查同父节点等半径子环是否相交的局部判据；不是全局无碰撞证明 | Lab TECHNICAL_REVIEW 明确区分 |
| **Betti 数 b₁** | 第一同调数（环/洞的数量）；对紧致有向曲面：b₁ = 2g + b − 1 | DOCX 复核指出平面 n 洞 b₁=n；单 1-handle 连两边界 b₁=2（≠3）|
| **图论环秩** | cycle_rank = E − N + C（图的环空间维数）；≠ 曲面 b₁ | HTML / experiment_c_inverse_design |
| **MIC** | Minimum Image Convention，最小镜像约定（周期边界跨键矢量需做 min(x, L−x)） | HTML 指出 verify_fractal_net.py 缺失 MIC 导致三角格子键稀释曲线归零 |

## 力学与刚性

| 术语 | 定义 | 备注 |
|------|------|------|
| **Maxwell 计数** | z_c = 2d（d 维）；一般位置中心力网络的等静基准 | ERROR_LOG / 文献 |
| **刚性渗流阈值 p_c** | 键/格点稀释下系统变刚性的临界点 | Jacobs & Thorpe |
| **方格最近邻格子** | z=4, 等静但不支持剪切，存在亚广延软模，病态宿主 | DOCX / 文献（Ellenbroek & Mao 2011）⚠️ **材料冲突**：ERROR_LOG 声称方格天然临界，复核报告纠正为病态宿主 |
| **Generic 三角格子** | z=6, p_c≈0.6602 (键稀释)，干净的刚性渗流 | 复核报告推荐 |
| **活动边 active edge** | 张力为正的索段；活动边比例、平均配位数随预张力变化 | Lab mechanics 代理 |
| **单边约束 (tension-only)** | 索只能承拉，受压时松弛 T = max(0, k(l − l₀)) | 原始草稿代码缺失此裁剪，HTML 实测 7.55% 负张力 |
| **临界慢化** | τ ~ \|T − T_c\|^(−νz)；近临界点弛豫时间发散，与实时预算冲突 | 复核报告（ν≈1.21, z≈2 → τ ~ \|ΔT\|^(−2.42)）|
| **临界预张力 T_c** | 刚性-柔性相变对应的预张力值 | 需台架实测 |

## 估计与信息

| 术语 | 定义 | 备注 |
|------|------|------|
| **FIM** | Fisher Information Matrix，Fisher 信息矩阵 | Lab observability 替换了原始量纲有问题的 κ 阈值 |
| **CRLB** | Cramér-Rao Lower Bound，克拉美-罗下界 | Lab observability 输出 |
| **可观性秩** | FIM 正特征值的个数；≠ FIM 秩 | Lab observability 报告 |
| **⚠️ FIM κ 阈值** | 原始 fractal_net.py 用 κ = √(1+λ)，阈值 1.5/3 划分强/中/弱可观。**已被 Lab 代码废弃**，因为阈值依赖于 H 的尺度（有量纲，非普适）。新 Lab 改为秩、零空间、条件数、CRLB | 复核 / Lab README |

## 储备池

| 术语 | 定义 | 备注 |
|------|------|------|
| **ESN** | Echo State Network，回声状态网络（储备池计算的主流实现） | ReservoirPy 内置 |
| **Reservoir 节点** | 固定内部权重的递归网络，只训练读出层 | ReservoirPy.nodes.Reservoir |
| **LeakyReservoir** | Lab 自带的软件储备池代理 | cdsi.reservoir |
| **Model** | ReservoirPy 的完整 ESN 管道（Reservoir → Ridge） | reservoirpy.model |
| **记忆容量 Memory Capacity** | 储备池能回忆的滞后输入量（10 折交叉验证） | DOCX 实验 B |
| **fading memory** | 衰减记忆（储备池关键性质） | Nature Electronics 综述 |

## 缩写对照

| 缩写 | 正确全称 |
|------|---------|
| GNN | Graph Neural Network（不是 Global NN）|
| FIM | Fisher Information Matrix（不是 Financial Information Matrix）|
| b₁ | 第一 Betti 数（环数/洞数，同调不变量）|
| df / d_f | 相似/盒维数（不是 Hausdorff 维数）|
| z | 平均配位数（coordination number）|
