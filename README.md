<a id="top"></a>

<div align="center">

# 🤖 awesome-robotics

**探索机器人世界 · 从硬件到智能**

🤖 A curated collection of robotics and embodied AI resources, covering VLA models, humanoid robots, robotic arms, SLAM, simulation, and embedded systems.

机器人 / 具身智能 / 嵌入式系统 / 人工智能

连接代码、硬件、模型与学习资料。

**247 个资源条目** &nbsp; · &nbsp; **4 大方向** &nbsp; · &nbsp; **8 个机器人专题**

[🚀 快速开始](#quick-start) · [🧭 资源导航](#navigation) · [🆕 本期精选](#weekly) · [参与贡献](CONTRIBUTING.md) · [English quick guide](docs/start-here-en.md)

[![Catalog checks](https://github.com/ShuaixinHuang/awesome-robotics/actions/workflows/catalog.yml/badge.svg?branch=main)](https://github.com/ShuaixinHuang/awesome-robotics/actions/workflows/catalog.yml)

</div>

---

### 维护记录

仓库维护者 [ShuaixinHuang](https://github.com/ShuaixinHuang) 于 [2026-11-14](https://github.com/ShuaixinHuang/awesome-robotics/commit/27f478c576bcaa6328fe71e3798d28c7da2e5110) 新增 LeLab，更新实践路线并加入清单检查。此前于 [2026-10-23](https://github.com/ShuaixinHuang/awesome-robotics/commit/60c2161) 更新机器人资源，并合并了社区提交的 [SO-ARM 102（PR #1）](https://github.com/ShuaixinHuang/awesome-robotics/pull/1)。

[更新日志](CHANGELOG.md) · [提交历史](https://github.com/ShuaixinHuang/awesome-robotics/commits/main/) · [报告失效链接或推荐资源](https://github.com/ShuaixinHuang/awesome-robotics/issues/new/choose)

<a id="navigation"></a>

## 🧭 资源导航

| 方向 | 内容概览 | 条目数 |
| :--- | :--- | ---: |
| [🤖 机器人项目](#robots) | 具身智能、运动控制、机械臂、无人机、自动驾驶与仿真 | 185 |
| [🔌 嵌入式系统](#embedded) | 开发板、固件开发、串口调试、CAN 报文过滤与解码、边缘视觉、智能硬件与 DIY 电子项目 | 18 |
| [⚙️ 架构与操作系统](#arch-os) | RISC-V、实时操作系统与机器人运行时 | 5 |
| [🧠 机器学习](#ml) | 数据集划分、视觉语言模型、推理引擎、视觉与语音工具 | 39 |

<a id="quick-start"></a>

## 🚀 按目标快速开始

可以先在仿真中加载一个机器人模型，再用示例数据学习回放或训练。仿真、采集、VLA 和 ROS 2 的具体步骤见 [机器人实践路线](docs/learning-paths.md)。

| 目标 | 入口 | 适合查找 |
| --- | --- | --- |
| 学习机器人感知与定位 | [SLAM、感知与状态估计](#slam) · [按录包话题选 VINS 配置](docs/learning-paths.md#vins-euroc-inputs) · [用 evo 评估轨迹](docs/learning-paths.md#evo-trajectory) | 教材代码、视觉惯性定位、激光建图、轨迹误差 |
| 排查 LIO-SAM 提示点云缺少时间戳 | [选 ROS 分支并离线查看点云字段](docs/learning-paths.md#lio-sam-fields) | 雷达与 IMU 话题、逐点时间、激光线号 |
| 核对传感器坐标变换 | [用 SciPy 检查已知点](docs/learning-paths.md#sensor-transform) | 四元数顺序、旋转与平移、逆变换 |
| 排查转弯时激光测距点跳到地图另一侧 | [用 SciPy 对比偏航角平均值与旋转插值](docs/learning-paths.md#yaw-interpolation) | 时间戳、跨越 ±180°、Slerp |
| 排查 Apollo 地图上的车头偏转 90° | [用四组姿态核对车头方向](docs/learning-paths.md#apollo-heading) | 四元数、车体前向轴、航向角 |
| 排查卫星定位轨迹方向错误 | [用 pyproj 比较两种经纬度顺序](docs/learning-paths.md#gnss-axis-order) | GNSS、ROS 2 NavSatFix、UTM 投影 |
| 排查相机测距偏差 | [用 OpenCV 比较两种 ArUco 边长设定](docs/learning-paths.md#aruco-marker-scale) | 角点检测、深度估计、重投影误差 |
| 排查相机画面中整体偏移的检测框 | [用 YOLOX 示例还原原图坐标](docs/learning-paths.md#yolox-box-coordinates) | 等比缩放、图像填充、检测框坐标 |
| 排查更换视觉模型后相机图像尺寸不匹配 | [对照 Qwen2-VL 和 Qwen3-VL 的预处理配置](docs/learning-paths.md#qwen-vl-camera-grid) | 图像分块、宽高对齐、模型版本 |
| 排查有检测框却没有标签的画面 | [比较 GroundingDINO 的两个阈值](docs/learning-paths.md#groundingdino-thresholds) | 开放集检测、空标签、框与短语配对 |
| 排查旧视觉模型的 `.pb` 文件只有一百多字节 | [核对 SqueezeNet 的两个模型文件](docs/learning-paths.md#caffe2-lfs) | Caffe2、源码 ZIP、Git LFS 指针 |
| 排查离线部署时缺失的模型权重 | [核对 DeepSeek-V3 第 160 个分片](docs/learning-paths.md#deepseek-v3-shards) | 权重索引、输出层、多词元预测 |
| 排查追踪红色标记时误选绿色物体的问题 | [用 OpenCV 比较两种取色方法](docs/learning-paths.md#pi-red-marker) | 树莓派、HSV 色相、最大轮廓 |
| 排查双目相机缺少右图 | [核对小觅相机型号和图像流模式](docs/learning-paths.md#mynt-eye-stereo) | ROS 1 驱动包、D 系列左右图与深度 |
| 排查离线读取深度图时第二行开始错位 | [用 Rosbags 和 NumPy 对照解码同一帧](docs/learning-paths.md#ros-image-step) | ROS 2 Image、行尾填充、像素字节序 |
| 排查 Tello 状态示例在 Python 3 中的类型错误 | [离线读取电量和高度](docs/learning-paths.md#tello-state-bytes) | 字节解码、字段顺序、缺失值 |
| 生成参数化机器人模型 | [用 Xacro 调整双相机支架间距](docs/learning-paths.md#xacro-mounts) | URDF、固定关节、左右对称布局 |
| 排查支架外观正常、碰撞模型却大了千倍 | [用 Trimesh 核对同一 STL 的两组缩放](docs/learning-paths.md#trimesh-urdf-scale) | URDF、碰撞几何、毫米与米 |
| 判断相机是否跟随机械臂运动 | [从 Cobot Magic 的 URDF 查相机安装位置](docs/learning-paths.md#cobot-camera-links) | URDF、相机支架、关节状态 |
| 训练机器人操作策略 | [具身智能与 VLA](#vla) | 模型、训练与推理入口 |
| 排查转换示范数据后夹爪指令没有更新 | [用 h5py 写入并读回 ACT 的动作数据](docs/learning-paths.md#act-gripper-write) | HDF5、双臂仿真、索引赋值 |
| 检查训练集和验证集是否共用同一段示范 | [用 PushT 帧数比较两种划分方式](docs/learning-paths.md#episode-split) | 模仿学习、episode、数据泄漏 |
| 开发机械臂应用 | [机械臂、抓取与操作](#manipulation) | 驱动、运动规划、抓取与操作基准 |
| 理解机械臂伸直时的运动限制 | [用 Modern Robotics 比较三种肘角](docs/learning-paths.md#arm-tip-singularity) | 末端速度、雅可比矩阵、奇异位形 |
| 研究运动控制 | [人形与足式机器人](#legged) | 强化学习、全身控制和硬件资料 |
| 排查离线预览与 ROS 2 地图上下颠倒 | [用 Nav2 测试地图逐格核对行序](docs/learning-paths.md#nav2-grid-row-order) | PGM 图片、OccupancyGrid、栅格索引 |
| 理解移动机器人为什么绕路 | [用 NetworkX 比较两条路线](docs/learning-paths.md#grid-path-cost) | 栅格地图、A* 搜索、通行时间 |
| 检查小车原地转向时是否碰墙 | [用 Shapely 比较四个朝向](docs/learning-paths.md#turning-footprint) | 车身轮廓、通道宽度、角度采样 |
| 排查差速小车限速后转弯半径增大的原因 | [用 RobotPy 比较两种限速方法](docs/learning-paths.md#differential-wheel-limits) | 左右轮速、底盘角速度、转弯半径 |
| 排查目标轮速归零后仍满幅输出的问题 | [用 simple-pid 回放同一组轮速读数](docs/learning-paths.md#pid-wheel-speed-limits) | 积分饱和、输出限幅、驱动指令 |
| 排查巡逻中没有响应的拍照请求 | [用 py_trees 比较选择器的两种记忆设置](docs/learning-paths.md#py-trees-selector) | 行为树、任务优先级、分支切换 |
| 无硬件学习 ROS 2 移动导航 | [Gazebo、Nav2 实践路线](docs/learning-paths.md#ros2-navigation) | 仿真、定位、路径规划和目标点导航 |
| 无硬件练习 ROS 2 录包与回放 | [录制与回放](docs/learning-paths.md#ros2-record-replay) · [用 Python 离线读取](docs/learning-paths.md#rosbags-offline) | 话题录制、消息内容检查和回放 |
| 排查 ROS 2 回调时序 | [Jazzy 运行事件跟踪](docs/learning-paths.md#ros2-callback-tracing) | 采集运行事件并检查订阅回调耗时 |
| 构建仿真与采集流程 | [用 MuJoCo 核对臂尖位置](docs/learning-paths.md#mujoco-site-positions) · [仿真、数据集与遥操作](#simulation) | 关节状态、仿真轨迹、数据采集与遥操作 |
| 给 ESP32 传感器节点预留配置空间 | [离线检查分区表](docs/learning-paths.md#esp32-partitions) | NVS 容量、应用分区对齐、地址重叠 |
| 给 Bittle 或 Nybble 选择 OpenCat 固件 | [按主板找到 Arduino 工程](docs/learning-paths.md#opencat-board) | NyBoard、BiBoard、缺少 `src/OpenCat.h` |
| 排查轮子正转时编码器计数突然变小 | [用 pySerial 回环测试两种读法](docs/learning-paths.md#serial-encoder-lines) | 串口、换行符、分段接收 |
| 核对树莓派记录的 PM2.5 与仪表盘读数 | [从一帧 PMS7003 数据读出两组浓度](docs/learning-paths.md#pms7003-fields) | 串口帧、标准颗粒物、大气环境、MQTT |
| 排查关节日志里混入的 CAN 扩展帧 | [用 python-can 对比两种接收过滤器](docs/learning-paths.md#can-standard-id-filter) | 标准帧、扩展帧、ID 掩码 |
| 排查关节电流读数异常 | [用 cantools 离线解码 CAN 报文](docs/learning-paths.md#can-signed-current) | DBC 信号定义、有符号整数、电流换算 |
| 排查 3D8 光立方沿 z 轴镜像显示 | [用一个亮点核对帧缓冲区位序](docs/learning-paths.md#cube-3d8-bit-order) | Arduino、LED 点阵、字节与位掩码 |
| 排查 Gameduino 能显示文字却加载不了图片 | [找到示例图片并核对存放位置](docs/learning-paths.md#gameduino-jpeg) | Arduino、microSD 根目录、JPEG |
| 比较激光光斑偏移一个像素的影响 | [读 RoboPeak 扫描仪的测距公式](docs/learning-paths.md#robopeak-pixel-shift) | 光斑中心、三角测距、相对变化 |

[↑ 返回顶部](#top)

---

<a id="weekly"></a>

## 🆕 本期精选 · 2026-12-18

### 做定位实验时，怎样选工具？

| 手头的数据 | 想解决的问题 | 官方入口 |
| :--- | :--- | :--- |
| 多相机图像，或图像与 IMU 数据 | 标定相机内外参，或估计相机与 IMU 的相对位姿和时间偏移 | [Kalibr](https://github.com/ethz-asl/kalibr) |
| 连续的激光雷达点云 | 用 ICP 估计传感器运动，可先用 `kiss_icp_pipeline --help` 查看输入选项 | [KISS-ICP](https://github.com/PRBonn/kiss-icp) |
| 估计轨迹与参考轨迹 | 用 `evo_ape` 查看绝对位姿误差，用 `evo_rpe` 评估一段运动的相对位姿误差 | [evo](https://github.com/MichaelGrupp/evo) |

这三项可独立使用。比较不同算法前，先确认轨迹对应同一段运动，并统一时间戳单位、坐标系和对齐设置。本期核查了上游说明文档，未运行示例。

<details>
<summary>查看历史精选</summary>

### 历史精选 · 2026-12-10

ROS 2 录包可以回放话题消息。要排查订阅回调何时执行、执行了多久，可以另外采集一份运行事件跟踪。需要在同一负载下比较不同配置时，可以再选择对应的性能基准。

| 项目 | 用途 | 官方来源 |
| :--- | :--- | :--- |
| ros2_tracing | 在 Linux 上采集 ROS 2 运行事件并保存为 CTF 跟踪 | [Jazzy 分支](https://github.com/ros2/ros2_tracing/tree/jazzy) |
| tracetools_analysis | 分析 CTF 跟踪，借助示例笔记本查看订阅回调耗时 | [Jazzy 回调耗时笔记本](https://github.com/ros-tracing/tracetools_analysis/blob/jazzy/tracetools_analysis/analysis/callback_duration.ipynb) |
| RobotPerf | 按感知、定位、控制、操作或导航选择 ROS 2 性能基准负载 | [上游基准目录](https://github.com/robotperf/benchmarks/tree/main/benchmarks) |

见 [ROS 2 运行事件跟踪实践](docs/learning-paths.md#ros2-callback-tracing)。本期核查了 Jazzy 官方文档与上游仓库，示例尚未在本仓库运行。

### 历史精选 · 2026-12-07

本期补齐 ROS 2 从录包到复盘的入口。用 Jazzy 自带的示例节点产生 `/chatter` 消息，录成 MCAP，检查消息数量，再回放给订阅节点。可以先跑通这条路线，再处理仿真或实际采集的日志。

| 项目 | 本期更新 | 官方来源 |
| :--- | :--- | :--- |
| rosbag2 | 新增录制、查看和回放 ROS 2 话题的工具条目 | [Jazzy 录制与回放教程](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html) |
| MCAP CLI | 新增本地检查 MCAP 文件的入口，可查看时长、频道和消息数 | [MCAP CLI 指南](https://mcap.dev/guides/cli) |

见 [ROS 2 录制与回放实践](docs/learning-paths.md#ros2-record-replay)。本期新增收录依据官方文档，示例尚未在本仓库运行。

### 历史精选 · 2026-11-22

本期补齐 ROS 2 移动导航的仿真入口。可以先用 Gazebo 启动示例机器人，再在 RViz 中初始化位姿并发送导航目标。

| 项目 | 本期更新 | 官方来源 |
| :--- | :--- | :--- |
| Gazebo Sim | 新增仿真器条目，提供 ROS 2 与 Gazebo 版本配对入口 | [Gazebo 安装指南](https://gazebosim.org/docs/latest/ros_installation/) |
| ros_gz | 新增 ROS 2 与 Gazebo 的桥接和仿真启动工具 | [官方仓库](https://github.com/gazebosim/ros_gz) |
| LidarView 5.3 | 新增 ROS 2 点云实时查看和 MCAP 回放入口 | [Kitware 发布说明](https://www.kitware.com/lidarview-5-3-now-connected-to-ros2/) |
| Mobile ROS | 新增 Android 端 ROS 2 话题和日志查看工具 | [作者公告](https://discourse.openrobotics.org/t/mobile-ros-an-open-source-ros-2-app-for-your-phone/60045) |
| Nav2 | 为已有条目补充 Jazzy 入门页及 [无硬件实践路线](docs/learning-paths.md#ros2-navigation) | [Nav2 Jazzy 入门](https://docs.nav2.org/jazzy/getting_started/index.html) |

本期核查了上游仓库与官方文档。仿真路线尚未在本项目中运行。

### 历史精选 · 2026-11-14

本期新增 **LeLab**，更新已收录的 **MuJoCo、LeRobot、OpenPI**。11 月 14 日是本期核查日期；新增收录不等于项目首次开源。

| 项目 | 本期更新 | 可以尝试什么 | 官方来源 |
| :--- | :--- | :--- | :--- |
| [MuJoCo 4.0.1](https://github.com/google-deepmind/mujoco) | 11 月 11 日发布 | 修复 4.0.0 稀疏 Cholesky 分解可能导致错误加速度、收敛慢或发散的问题；Windows 可使用 Studio Web Viewer。 | [版本说明](https://github.com/google-deepmind/mujoco/releases/tag/4.0.1) |
| [LeLab](https://github.com/huggingface/leLab) | 本期新增官方图形界面 | 在浏览器中完成 LeRobot 机械臂校准、遥操作、数据采集、训练和回放。 | [官方 README](https://github.com/huggingface/leLab#readme) |
| [LeRobot](https://github.com/huggingface/lerobot) | 更新使用入口 | 按数据集、训练、硬件采集选择安装 extras，再连接数据采集与策略训练流程。 | [官方入门](https://huggingface.co/docs/lerobot/installation) |
| [OpenPI](https://github.com/Physical-Intelligence/openpi) | 补充实践路线 | 使用 π₀、π₀-FAST、π₀.₅ 检查点尝试推理，再按自有数据适配微调。 | [官方 README](https://github.com/Physical-Intelligence/openpi#readme) |

新增 [实践路线](docs/learning-paths.md)，按“先仿真、再采集、再训练”选择入口。以上依据官方仓库与发布说明核查，未进行模型训练或真机部署。

### 历史精选 · 2026-10-19—10-23

截至 10 月 23 日，本轮新增 **2 个资源条目**，更新 MuJoCo、PlanSys2 的版本动态。以下日期采用官方发布说明或作者公告，不采用论坛最后回复日期；新增收录不等于首次开源。已核查公开说明，尚未安装或复现，历史资源未全量复核。

| 项目 | 本周事件 | 可以尝试什么 | 日期来源 |
| :--- | :--- | :--- | :--- |
| [MuJoCo 3.17.0](https://github.com/google-deepmind/mujoco) | 10 月 22 日发布 | 使用新增 batch API 在线程池中运行同一模型的多组仿真。 | [官方 Release](https://github.com/google-deepmind/mujoco/releases/tag/3.17.0) |
| [PlanSys2 4.0.0](https://github.com/PlanSys2/ros2_planning_system) | 10 月 21 日作者发布公告 | 尝试默认 Kairos 规划器与 STN 行为树执行；Humble、Jazzy、Kilted、Lyrical 二进制包按各发行版后续 sync 提供。 | [作者公告](https://discourse.openrobotics.org/t/plansys2-4-0-0-released-robust-and-covering-pddl-from-1-2-to-pddl/59031) |
| [ros2_pulse 0.7.0](https://github.com/TanayK07/ros2_pulse) | 10 月 21 日发布 | 查看每个发布者和订阅者的计数，通过 /diagnostics 接入机器人诊断工具。 | [官方 Release](https://github.com/TanayK07/ros2_pulse/releases/tag/v0.7.0) |
| [robot-data-diff](https://github.com/yafetashenafi790-lgtm/robot-data-diff) | 10 月 19 日作者介绍 | 比较 LeRobot 数据集两个版本的 episode、统计与 schema 变化，输出 HTML 报告。 | [作者公告](https://discourse.openrobotics.org/t/robot-data-diff-episode-aware-diffs-for-lerobot-datasets/58956) |



### 历史精选 · 2026-10-12—10-15

本周截至 10 月 15 日，精选 **3 项官方动态**：MuJoCo 新版本、PlanSys2 规划器迁移公告与 DendROS 作者介绍。本轮新增 **3 个资源条目**（PlanSys2、Kairos、DendROS），并更新已收录的 MuJoCo；新增收录不等于本周首次开源。日期依据官方 Release 或作者公告，论坛最后回复日期不作为发布日期。

| 项目 | 本周事件 | 可以尝试什么 | 日期来源 |
| :--- | :--- | :--- | :--- |
| [MuJoCo 3.16.0](https://github.com/google-deepmind/mujoco) | 10 月 14 日发布新版本 | 尝试编译时缩放模型与保留原始建模方式的 XML 保存选项；版本包含 API 变更，升级前查看迁移说明。 | [官方 Release](https://github.com/google-deepmind/mujoco/releases/tag/3.16.0) |
| [PlanSys2](https://github.com/PlanSys2/ros2_planning_system) / [Kairos](https://github.com/PlanSys2/kairos) | 10 月 13 日公告将迁移至 Kairos 与 STN 行为树构建器 | 用 Kairos 命令行或 C++ 库尝试时序与数值 PDDL 规划；PlanSys2 集成按公告先进入 Rolling，其他发行版随后跟进。 | [作者公告](https://discourse.openrobotics.org/t/plansys2-moves-to-kairos-and-stn/58838) |
| [DendROS](https://github.com/mlisi1/DendROS) | 10 月 12 日作者介绍开源工具（MIT） | 为 ROS 2 节点日志分组着色，在实时 launch 日志中搜索和过滤；当前 shell 集成为 Bash，作者使用 Jazzy 开发测试。 | [作者公告](https://discourse.openrobotics.org/t/dendros-colored-ros2-terminal-output-with-utils/58797) |

以上已查看官方仓库、发布说明与作者公告，尚未本地安装或复现；本轮未逐项重新验证历史资源。



### 2026-10-05—10-08 历史精选

本周截至 10 月 8 日，新增 **3 个资源条目**，并更新已收录的 **MuJoCo** 版本动态。日期依据作者公告或官方 Release，区分开源公告、开发者预览与已有项目的新版本，不将公告日期等同于仓库首次创建日期。

| 项目 | 本周事件 | 可以尝试什么 | 日期来源 |
| :--- | :--- | :--- | :--- |
| [DialoStack](https://github.com/aquintan4/DialoStack) | 10 月 6 日作者宣布开源（MIT） | 用麦克风和扬声器做语音点单、讲解或问答游戏，支持 Ollama；机器人动作层目前支持 NAO。 | [作者 / 官方公告](https://discourse.openrobotics.org/t/dialostack-task-oriented-spoken-dialogue-for-ros-2-with-the-llm-kept-out-of-the-control-flow/58631) |
| [hold_and_weld](https://github.com/silanus23/hold_and_weld) | 10 月 6 日发布 v0.3.0 公告 | 在 RViz2 中配置双臂工作站，一只机械臂夹持，另一只沿 CAD 提取的焊缝运动；目前为仿真概念验证。 | [作者 / 官方公告](https://discourse.openrobotics.org/t/hold-and-weld-v0-3-0-configurable-dual-arm-welding-grasping-framework/58628) |
| [ROS 2 Task Resilience](https://github.com/dlanov/ros2-task-resilience) | 10 月 5 日公布开源开发者预览 | 运行无需硬件的 Nav2 两步任务，模拟监督进程退出后恢复任务；早期实验项目，Apache-2.0。 | [作者 / 官方公告](https://discourse.openrobotics.org/t/ros-2-task-resilience-experimental-mission-persistence-and-restart-recovery-with-nav2/58583) |
| [MuJoCo 3.15.0](https://github.com/google-deepmind/mujoco) | 10 月 5 日发布新版本 | 用已有机器人模型做接触动力学实验；此版本修复 Windows 资源归档路径，并更新阻尼与柔性体计算。 | [作者 / 官方公告](https://github.com/google-deepmind/mujoco/releases/tag/3.15.0) |

以上项目已查看公开代码与官方说明，尚未本地安装或复现。

### 2026-09-21—09-27 历史精选

本轮新增 **2 个本周宣布开源的项目**，另收录 **1 个本周发布新版本的项目**。根据官方发布说明确认日期；仅发布论文、代码尚未开放的项目暂不收录。

| 项目 | 本周事件 | 可以尝试什么 | 官方日期来源 |
| :--- | :--- | :--- | :--- |
| [Intrinsic Core](https://github.com/intrinsic-ai/intrinsic-core) | 9 月 22 日宣布开源 | 组合运动规划、抓取和感知模块，搭建机械臂数字孪生工作站。 | [官方公告](https://www.intrinsic.ai/blog/posts/introducing-intrinsic-core) |
| [Intrinsic OMTS](https://github.com/intrinsic-ai/intrinsic-omts) | 9 月 22 日随 Core 宣布开放 | 改造机床上下料示例，调整工作站布局、行为树和夹爪控制。 | [官方公告](https://www.intrinsic.ai/blog/posts/introducing-intrinsic-core) |
| [Isaac ROS 5.0](https://nvidia-isaac-ros.github.io/) | 9 月 21 日发布新版本 | 尝试 GPU 加速感知与机器人开发助手；需要匹配 NVIDIA 硬件和软件环境。 | [版本说明](https://nvidia-isaac-ros.github.io/releases/index.html#isaac-ros-5-0-0-september-21-2026) |

以上项目已查看官方代码与说明，尚未本地安装或复现。详细用途和许可说明见下方对应分类。


</details>

---

<a id="robots"></a>

## 🤖 1. 机器人项目 · Robotics

| 模型与机器人平台 | 感知、仿真与工具 |
| :--- | :--- |
| [🧩 具身智能与 VLA](#vla) | [🚗 自动驾驶](#driving) |
| [🦿 人形与足式机器人](#legged) | [📡 SLAM、感知与状态估计](#slam) |
| [🦾 机械臂、抓取与操作](#manipulation) | [🌐 仿真、数据集与遥操作](#simulation) |
| [🚁 无人机与空中机器人](#aerial) | [🛠️ SDK、工具与创客资源](#tools) |

<a id="vla"></a>

### 1.1 具身智能与VLA大模型

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **XR-1 VLA模型** | 北京人形机器人创新中心 | [GitHub](https://github.com/Open-X-Humanoid/XR-1) | 通过统一视觉与运动表示学习构建视觉-语言-动作模型，提供项目说明与模型使用入口。 |
| **DexVLA** | 多机构联合 | [GitHub](https://github.com/juruobenruo/DexVLA) | 基于Qwen2-VL的视觉-语言-动作模型，支持单臂、双臂和灵巧手等多种机器人形态的通用控制。 |
| **ManiFoundation** | 新加坡国立大学/清华大学 | [GitHub](https://github.com/NUS-LinS-Lab/ManiFM) | 通用机器人操作基础模型，通过接触合成实现对刚性、铰接和可变形物体的操作。 |
| **RoboticsDiffusionTransformer (RDT-1B)** | 清华大学 | [GitHub](https://github.com/thu-ml/RoboticsDiffusionTransformer) | 双臂机器人操控基础模型，采用扩散Transformer架构，在多种双臂操控任务上取得SOTA效果。 |
| **RoboBrain 2.5** | 智源研究院 (FlagOpen)/北京大学 | [GitHub](https://github.com/FlagOpen/RoboBrain2.5) | 新一代具身AI基础模型，支持精确3D空间推理、深度感知坐标预测和时序建模，CVPR 2025延续工作。 |
| **WholebodyVLA** | 上海AI实验室 (OpenDriveLab) | [GitHub](https://github.com/OpenDriveLab/WholebodyVLA) | ICLR 2026，面向人形机器人全身移动操作控制的统一潜空间VLA模型。 |
| **X-VLA** | 2toinf 等 | [GitHub](https://github.com/2toinf/X-VLA) | ICLR 2026，软提示Transformer跨形态VLA模型，AgiBot World挑战赛(IROS 2025)冠军。 |
| **WALL-OSS具身基础模型** | 自变量机器人 (X Square Robot) | [GitHub](https://github.com/X-Square-Robot/wall-x) | 自变量机器人开源的WALL系列具身基础模型训练与推理框架，含WALL-OSS等VLA模型，预训练即可直接上真机执行操作。 |
| **Galaxea G0 / GalaxeaVLA** | 星海图 (Galaxea AI) | [GitHub](https://github.com/OpenGalaxea/GalaxeaVLA) | 星海图开源的双系统VLA模型G0/G0.5系列与500+小时真实场景开放世界数据集，支持长程移动操作的预训练、微调与真机部署。 |
| **GraspVLA抓取基础模型** | 银河通用 & 北京大学 (PKU-EPIC) | [GitHub](https://github.com/PKU-EPIC/GraspVLA) | 基于十亿帧合成数据SynGrasp-1B预训练的抓取基础模型，纯仿真训练即可零样本迁移到真实世界开放词汇抓取。CoRL 2025。 |
| **InternVLA-M1** | 上海人工智能实验室 (InternRobotics) | [GitHub](https://github.com/InternRobotics/InternVLA-M1) | 空间引导的视觉-语言-动作框架，基于Qwen2.5-VL统一空间定位与动作头训练，面向通用机器人操作策略，MIT协议开源。 |
| **DexGraspVLA灵巧抓取** | 灵初智能 (PsiBot) & 北京大学 | [GitHub](https://github.com/Psi-Robot/DexGraspVLA) | 层级式灵巧抓取VLA框架，以VLM作高层规划器、扩散策略作低层控制器，杂乱场景灵巧手抓取成功率超90%。AAAI 2026 Oral。 |
| **MiMo-Embodied跨具身大模型** | 小米 (Xiaomi MiMo) | [GitHub](https://github.com/XiaomiMiMo/MiMo-Embodied) | 小米开源的首个跨具身基础模型，统一自动驾驶与具身智能两大领域，在29项具身与驾驶基准上取得领先性能。 |
| **RynnVLA-001** | 阿里巴巴达摩院 | [GitHub](https://github.com/alibaba-damo-academy/RynnVLA-001) | 基于视频生成模型预训练的VLA模型，利用人类第一视角视频演示提升机械臂操作能力，已开源训练代码与预训练权重。ICRA 2026。 |
| **InternVLA-A 系列** | 上海人工智能实验室（InternRobotics） | [GitHub](https://github.com/InternRobotics/InternVLA-A-series) | 统一视觉语言理解、未来预测与动作生成；当前主分支介绍 A1.5，A1 代码位于 InternVLA-A1 分支。仓库注明非商业许可，发布状态见 README。 |
| **LeRobot** | Hugging Face | [GitHub](https://github.com/huggingface/lerobot) | 基于 PyTorch 的机器人学习工具库，提供统一硬件接口、数据采集、策略训练与评估，覆盖模仿学习和 VLA 等方法。[v0.7.1](https://github.com/huggingface/lerobot/releases/tag/v0.7.1) 起，已登录用户的 Trackio 训练指标默认同步到私有 Hugging Face Space，可用 `--trackio.push_to_hub=false` 保留在本地。 |
| **OpenVLA** | OpenVLA 团队 | [GitHub](https://github.com/openvla/openvla) | 面向机器人操作的视觉-语言-动作模型，提供模型权重入口、推理与微调代码；基础模型及数据的许可需分别查看。 |
| **OpenPI** | Physical Intelligence | [GitHub](https://github.com/Physical-Intelligence/openpi) | π₀、π₀-FAST 与 π₀.₅ 等机器人模型的代码和检查点入口，包含推理及自有数据微调示例；实际适配效果依赖机器人与任务。 |

<a id="legged"></a>

### 1.2 人形与足式机器人

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **具身中国（EmbodiedCN）** | 具身中国 | [中文](https://embodiedcn.com/) · [法语](https://entropyrobot.com/) · [西语](https://lookforbot.com/) | 人形机器人型号目录，支持按形态、用途和供应状态筛选并比较规格。型号页提供来源链接，供读者回查厂商资料。 |
| **Cubic Doggo CD-14A Googboi** | SphericalCowww | [GitHub](https://github.com/SphericalCowww/CubicDoggo_14A) | 搭载 SO-101 机械臂的四足机器人，使用 ROS 2 Jazzy 控制腿部和机械臂。作者提供搭建说明，并演示了步行、转向和抓取。仓库采用 MIT 许可证。 |
| **AgiBot X1开源人形机器人** | 智元机器人 (AgibotTech) | [推理](https://github.com/AgibotTech/agibot_x1_infer) \| [训练](https://github.com/AgibotTech/agibot_x1_train) \| [硬件](https://github.com/AgibotTech/agibot_x1_hardware) | 智元机器人X1完整开源人形机器人项目，包含推理模块、强化学习训练代码和全套硬件设计资料。 |
| **OpenLoong 青龙全身控制** | loongOpen | [GitHub](https://github.com/loongOpen/OpenLoong-Dyn-Control) | 人形机器人全身动力学控制软件，包含 MPC、WBC 与 MuJoCo 仿真示例。 |
| **Fourier N1 SDK 文档** | 傅利叶智能（FFTAI） | [文档仓库](https://github.com/FFTAI/fourier-grx-N1) | N1 SDK 安装、接口、运行模式与任务指南；此链接为文档仓库，SDK 与示例入口见其说明。 |
| **EngineAI Humanoid** | EngineAI（众擎机器人） | [GitHub](https://github.com/engineai-robotics/engineai_humanoid) | 双足机器人运动控制与强化学习策略真机部署框架，配合 engineai_legged_gym 使用。 |
| **Booster Gym** | 加速进化（Booster Robotics） | [GitHub](https://github.com/BoosterRobotics/booster_gym) | 面向人形机器人运动控制的强化学习训练框架，提供训练和部署说明。 |
| **Unitree Qmini开源双足机器人** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/Qmini) | 开源双足平台，提供全套BOM/装配指南、RoboTamer4Qmini控制框架与URDF模型。 |
| **萝博头 Roboto Origin** | 萝卜派对 (RoboParty) | [GitHub](https://github.com/Roboparty/roboto_origin) | 全栈开源的双足人形机器人，开放全部结构图纸、电子、训练与ROS2部署代码，零件可全部通过淘宝采购复刻。 |
| **OpenCat** | Petoi | [NyBoard](https://github.com/PetoiCamp/OpenCat-Quadruped-Robot) · [BiBoard](https://github.com/PetoiCamp/OpenCatEsp32-Quadruped-Robot) | 编写 Bittle 机器狗和 Nybble 机器猫的动作程序。Bittle X 和 Nybble Q 使用 BiBoard，下载源码后可[核对主板型号和工程目录](docs/learning-paths.md#opencat-board)。 |
| **小米CyberDog开源四足机器人** | 小米科技 | [GitHub](https://github.com/MiRoboticsLab/cyberdog_ros2) | 小米CyberDog四足机器人的开源软件和硬件资料。 |
| **Mini Pupper v4 RL** | MangDang | [GitHub](https://github.com/mangdangroboticsclub/mini_pupper_4_rl) | 小型四足机器人的步态强化学习训练代码与策略，配有[仿真模型](https://github.com/mangdangroboticsclub/mini_pupper_4_sim)和[训练教程](https://mini-pupper-rl-tutorial.readthedocs.io/)。训练与仿真仓库采用 Apache-2.0，作者演示使用的 ROS 2 导航集成尚待公开。 |
| **unitree_rl_gym** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_rl_gym) | 宇树科技四足/人形机器人强化学习训练框架，基于Isaac Gym。 |
| **unitree_rl_lab** | 宇树科技 (Unitree) | [IsaacLab](https://github.com/unitreerobotics/unitree_rl_lab) \| [MuJoCo](https://github.com/unitreerobotics/unitree_rl_mjlab) | 宇树科技机器人强化学习实现，分别基于Isaac Lab和MuJoCo。 |
| **Humanoid-Gym** | 多校联合 (RoboterAX等) | [GitHub](https://github.com/roboterax/humanoid-gym) | 基于Isaac Gym的人形机器人强化学习训练框架，支持零样本迁移至真实机器人。 |
| **Dreamwaq轮足机器人强化学习库** | yusongmin1 (哈尔滨工程大学) | [GitHub](https://github.com/yusongmin1/Dreamwaq) | 面向轮足机器人的强化学习框架，复现DreamWaQ系列的CVAE隐式地形估计算法并支持视觉-本体感知融合，基于Isaac Gym训练、MuJoCo Sim2Sim验证，已在山猫M20轮足机器人实机部署，另含Go2倒立/后腿站立任务。（原始方法见KAIST的[DreamWaQ](https://arxiv.org/abs/2301.10602)，ICRA 2023；其改进版[DreamWaQ++](https://dreamwaqpp.github.io/)发表于T-RO 2026，暂未开源。） |
| **g1-walk-sim2sim** | mohamedeyaad | [GitHub](https://github.com/mohamedeyaad/g1-walk-sim2sim) | Unitree G1 步态仿真项目，在 ROS 2 Jazzy 中运行 ONNX 策略，以 MuJoCo 模拟机器人并比较控制延迟对步态稳定性的影响。上游实验仅覆盖仿真。MIT。 |
| **Microduck** | Pollen Robotics | [GitHub](https://github.com/pollen-robotics/microduck) | 小型双足机器鸭的软件仓库，包含运动控制、感知与系统服务；强化学习训练代码通过 README 中的 microduck_rl 入口提供。 |
| **itwalks** | abdumutalipabay0 | [GitHub](https://github.com/abdumutalipabay0/itwalks) · [MIT](https://github.com/abdumutalipabay0/itwalks/blob/v0.3.1/LICENSE) | 导入小型足式机器人的 URDF 或 MJCF 模型后，可在 CPU 上用 MuJoCo 搜索步态。默认通过 [100 组仿真测试](https://github.com/abdumutalipabay0/itwalks/blob/v0.3.1/validation/EXAM.md#L18-L41)评估地面摩擦、舵机输出等变化对行走稳定性的影响。可导出[交互式三维演示](https://abdumutalipabay0.github.io/itwalks/robots/cat/)、视频和适用于 Arduino、ESP32 或 Raspberry Pi Pico 的控制程序。示例步态和控制程序尚未经实机验证。 |

<a id="manipulation"></a>

### 1.3 机械臂、抓取与操作

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **ManiSkill** | haosulab (Hillbot) | [GitHub](https://github.com/haosulab/ManiSkill) | SAPIEN操控技能框架，GPU并行化机器人仿真器和基准测试平台。 |
| **AnyGrasp** | 上海AI实验室 | [GitHub](https://github.com/graspnet/anygrasp_sdk) | 高效通用的6自由度抓取位姿估计算法，支持任意物体的机器人抓取检测。 |
| **vlm_arm** | 同济子豪兄 (TommyZihao) | [GitHub](https://github.com/TommyZihao/vlm_arm) | 机械臂+大模型+多模态 |
| **AgileX Cobot Magic** | 松灵机器人 (AgileX) | [模型仓库](https://github.com/agilexrobotics/mobile_aloha_sim) · [RViz 启动文件](https://github.com/agilexrobotics/mobile_aloha_sim/blob/f799ae0192c0c2bbd502ec4d9bbec8c2633acd1a/aloha_new_description/launch/display_aloha_tracer2_dabai.launch) | 移动双臂操作平台。可在 RViz 查看底盘、机械臂和相机的安装位置，也可用 Python [从 URDF 找出影响各相机位姿的关节](docs/learning-paths.md#cobot-camera-links)。 |
| **RoboTwin双臂操作基准** | 港大/上海AI Lab/松灵 (陈天行等) | [GitHub](https://github.com/RoboTwin-Platform/RoboTwin) | 面向双臂协作操作的可扩展数据生成器与基准平台，内置强域随机化与50+任务，支持多种主流策略基线评测。CVPR 2025 Highlight。 |
| **MPlib** | haosulab | [GitHub](https://github.com/haosulab/MPlib) | 轻量级机械臂运动规划库，支持运动规划与碰撞检测，可结合 SAPIEN 使用。 |
| **PiPER ROS** | 松灵机器人（AgileX Robotics） | [GitHub](https://github.com/agilexrobotics/piper_ros) | PiPER 机械臂 ROS 工作空间，提供机械臂控制、模型与相关示例。 |
| **SO-ARM100 / SO-ARM101** | The Robot Studio | [GitHub](https://github.com/TheRobotStudio/SO-ARM100) | 开源机械臂硬件项目，提供结构文件、物料清单和装配资料，可配合 LeRobot 进行遥操作、数据采集与模仿学习。 |
| **SO-ARM 102** | Robonine | [GitHub](https://github.com/roboninecom/SO-ARM-102) | 可 3D 打印的主从机械臂，具有五个机械臂自由度和一个独立平行夹爪控制坐标；公开 STEP、STL/3MF、物料清单、装配说明和 URDF/Xacro，采用 LeRobot SO-101 工作流程。[硬件预览视频](https://github.com/roboninecom/SO-ARM-102/blob/a62866a6d65efa4be7fd421e318ce8e649ac806a/assets/video/so-arm-102-preview.mp4)。 |
| **ACT** | Tony Z. Zhao 等 | [GitHub](https://github.com/tonyzhaozh/act) · [仿真示范录制脚本](https://github.com/tonyzhaozh/act/blob/742c753c0d4a5d87076c8f69e5628c79a8cc5488/record_sim_episodes.py#L161-L175) | Action Chunking with Transformers 的官方实现，包含双臂操作仿真任务、训练与评估代码。可用 [h5py](https://docs.h5py.org/en/stable/) [核对夹爪指令是否写入 HDF5](docs/learning-paths.md#act-gripper-write)。真机示例使用 ALOHA。 |
| **Diffusion Policy** | Cheng Chi 等 / Stanford REAL | [GitHub](https://github.com/real-stanford/diffusion_policy) | 通过动作扩散学习视觉运动策略的官方实现，提供机器人操作策略训练与评估代码，适合作为模仿学习研究基线。 |
| **ManyForge** | Marco Pastorio | [GitHub](https://github.com/pastoriomarco/manyforge) | 机械臂可视化编程框架，核心组件无需 ROS，可通过 ROS 2 集成，将同一程序用于仿真和真机。[v0.4.2](https://github.com/pastoriomarco/manyforge/releases/tag/v0.4.2) 提供 amd64 与 arm64 容器镜像。Apache-2.0。 |
| **SO101-hybrid-manipulation** | enesbirlik | [GitHub](https://github.com/enesbirlik/so101-hybrid-manipulation) | SO-101 机械臂的开源开发记录，包含 ROS 2 Jazzy、C++ ros2_control 接口、MoveIt 2 和基于 ArUco 的方块抓取与堆叠示例。Apache-2.0。 |
| **ROBOTIS Hand** | ROBOTIS | [GitHub](https://github.com/ROBOTIS-GIT/robotis_hand) \| [官方文档](https://docs.robotis.com/docs/systems/hx5_d20/introduction/) | 灵巧手的官方 ROS 2 软件包，仓库提供 MuJoCo 模型。[1.1.0](https://github.com/ROBOTIS-GIT/robotis_hand/releases/tag/1.1.0) 为 HX5-D20 rev3 新增启动脚本、机器人描述和触觉话题广播支持。Apache-2.0。 |
| **ufca_ik_moveit** | Weiwei Wan、Kensuke Harada | [GitHub](https://github.com/wanweiwei07/ufca_ik_moveit) | MoveIt 2 逆运动学插件，面向六转动关节机械臂，也支持固定一个关节的七轴机械臂。启动时从机器人模型读取运动链，无需为每款机械臂生成求解器。MIT。 |
| **plugged-in** | Yadunund | [GitHub](https://github.com/Yadunund/plugged-in) | AI for Industry Challenge 的 UR5e 插接策略，使用腕部相机定位接口并通过阻抗控制插入 SFP 或 SC 插头。上游提供 Gazebo 评估说明。Apache-2.0。 |
| **MoveIt 2** | MoveIt 社区 | [GitHub](https://github.com/moveit/moveit2) | ROS 2 机器人操作框架，整合运动规划、运动学、碰撞检测与执行接口，用于机械臂应用开发。 |
| **Modern Robotics** | NxRLab，Huan Weng 等 | [GitHub](https://github.com/NxRLab/ModernRobotics) · [Python 包](https://pypi.org/project/modern-robotics/) | 同名教材的配套代码库，提供 Python、MATLAB 和 Mathematica 实现。可用[两连杆练习](docs/learning-paths.md#arm-tip-singularity)计算不同姿态下实现同一末端速度所需的关节角速度。 |
| **Arm Planning Is Not Magic** | Autonomics Labs | [课程](https://autonomics-labs.github.io/arm-planning-is-not-magic/v2/) · [GitHub](https://github.com/autonomics-labs/arm-planning-is-not-magic) | 以仿真 UR5 为例的机械臂运动规划课程，涵盖运动学、碰撞检测、RRT 与 PRM、时间参数化和轨迹跟踪，提供交互式可视化、笔记本和练习。仓库采用 MIT 许可证。 |
| **teleop2servo** | AGH-CEAI | [GitHub](https://github.com/AGH-CEAI/teleop2servo) | 面向 ROS 2 Humble 的 MoveIt 2 Servo 输入工具，将键盘或游戏手柄输入转换为末端速度或关节速度指令。Apache-2.0。 |
| **batchplan-ros** | natsuku-lab | [GitHub](https://github.com/natsuku-lab/batchplan-ros) | ROS 2 批量运动规划工具，提供独立规划节点和可选的 MoveIt 插件，支持多臂逆运动学及碰撞感知规划。官方提供可在 CPU 上运行的 Panda 模拟硬件演示。Apache-2.0。 |
| **Intrinsic OMTS** | Intrinsic | [GitHub](https://github.com/intrinsic-ai/intrinsic-omts) | 2026-09-22 宣布开源的机床上下料参考应用，集成行为树、抓取、物体位姿估计与数字孪生；可以修改工作站布局和任务流程。代码为 Apache-2.0，FoundationPose 权重另受 NVIDIA 模型许可约束。 |
| **hold_and_weld** | Berkan Tali（silanus23） | [GitHub](https://github.com/silanus23/hold_and_weld) | ROS 2 双臂夹持与焊接框架，结合 CAD 抓取采样、焊缝提取与 MoveIt 2；可在 RViz2 调整工作站布局。2026-10-06 公告 v0.3.0，目前仅完成仿真验证，面向 Ubuntu 24.04 / ROS 2 Jazzy。 |

<a id="aerial"></a>

### 1.4 无人机与空中机器人

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **Prometheus自主无人机系统** | 阿木实验室 (amov-lab) | [GitHub](https://github.com/amov-lab/Prometheus) | 面向自主无人机的开源软件系统，支持目标检测、SLAM导航、编队控制等。 |
| **EGO-Planner** | 浙江大学FAST实验室 | [GitHub](https://github.com/ZJU-FAST-Lab/ego-planner) | 高效的无人机梯度引导在线局部规划器。 |
| **XTDrone无人机仿真平台** | robin-shaun | [GitHub](https://github.com/robin-shaun/XTDrone) | 基于PX4、ROS和Gazebo的无人机仿真平台，支持集群仿真。 |
| **OpenDroneLab** | palcode | [GitHub](https://github.com/palcode/opendronelab) | 基于 PX4 SITL、ROS 2 Jazzy 和 Gazebo Harmonic 的纯仿真环境，可用仿真真值评估视觉惯性里程计和状态估计，并提供 [MCAP 示例与回放布局](https://github.com/palcode/opendronelab/releases/tag/v0.1.0)。 |
| **浙江大学FAST实验室无人机项目** | 浙江大学FAST实验室 | [GitHub](https://github.com/ZJU-FAST-Lab/Fast-Drone-250) | 250mm自主无人机的硬件和软件设计。 |
| **香港科技大学空中机器人项目** | 香港科技大学 | [GitHub](https://github.com/HKUST-Aerial-Robotics/FIESTA) | 空中机器人在线运动规划的快速增量欧几里得距离场。 |
| **Ryze Tello SDK 与 Python 示例** | Ryze Tech · dji-sdk | [Ryze SDK 文档下载](https://www.ryzerobotics.com/tello/downloads) · [Tello-Python](https://github.com/dji-sdk/Tello-Python) | 查阅 Tello 状态字段和单位。仓库中的状态与视频示例基于 Python 2.7，使用 Python 3 时可先[离线解析状态报文](docs/learning-paths.md#tello-state-bytes)。 |
| **GCOPTER** | 浙江大学 FAST 实验室 | [GitHub](https://github.com/ZJU-FAST-Lab/GCOPTER) | 多旋翼飞行器轨迹优化框架，用于生成满足动力学约束的轨迹。 |

<a id="driving"></a>

### 1.5 自动驾驶

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **Apollo 自动驾驶平台** | 百度 | [GitHub](https://github.com/ApolloAuto/apollo) · [定位消息](https://github.com/ApolloAuto/apollo/blob/706a47a971c1a8d6f671fe86c0bb58c4a35d014e/modules/common_msgs/localization_msgs/pose.proto#L23-L48) | 在地图上绘制车辆位置和朝向。用 [SciPy 核对车头方向](docs/learning-paths.md#apollo-heading)，检查从 `Pose.orientation` 算出的航向角与 `Pose.heading` 是否一致。 |
| **UniAD** | OpenDriveLab (上海AI实验室) | [GitHub](https://github.com/OpenDriveLab/UniAD) | CVPR 2023最佳论文，面向规划的统一自动驾驶框架，整合感知、预测和规划。 |
| **BEVFormer** | 上海AI实验室/南京大学 | [GitHub](https://github.com/fundamentalvision/BEVFormer) | ECCV 2022，基于纯相机的BEV感知框架，用于3D目标检测和语义地图分割。 |
| **DiffusionDrive端到端自动驾驶** | 华中科技大学 & 地平线 (hustvl) | [GitHub](https://github.com/hustvl/DiffusionDrive) | 面向实时端到端自动驾驶的截断扩散策略模型，NAVSIM基准达88.1 PDMS且以45 FPS实时运行，CVPR 2025 Highlight。 |

<a id="slam"></a>

### 1.6 SLAM、感知与状态估计

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **视觉SLAM十四讲** | 高翔 | [GitHub](https://github.com/gaoxiang12/slambook2) | SLAM领域经典中文教程及配套代码，视觉SLAM入门必读。 |
| **Kalibr** | ETH Zürich ASL | [GitHub](https://github.com/ethz-asl/kalibr) | 标定多相机系统的内外参，支持相机与 IMU 的空间和时间联合标定。 |
| **OpenCV ArUco** | OpenCV 团队 | [标记检测教程](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html) · [位姿估计](https://docs.opencv.org/4.13.0/d5/d1f/calib3d_solvePnP.html) | 检测方形标记的编号和四个角点，结合相机内参与标记边长估计它在相机坐标系中的位姿。用[合成图像练习](docs/learning-paths.md#aruco-marker-scale)检查边长填错会怎样影响测距。 |
| **SciPy 空间变换** | SciPy Developers | [RigidTransform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.RigidTransform.html) · [Slerp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Slerp.html) | 将传感器测得的点换算到机器人基座坐标系，用[已知点](docs/learning-paths.md#sensor-transform)核对四元数顺序。测距时刻落在两次姿态记录之间时，可用[旋转插值](docs/learning-paths.md#yaw-interpolation)估计当时的车头朝向。 |
| **pyproj** | pyproj Contributors | [GitHub](https://github.com/pyproj4/pyproj) · [坐标转换示例](https://pyproj4.github.io/pyproj/stable/examples.html#transformations-from-crs-to-crs) | 将卫星定位的经纬度投影到以米为单位的平面坐标系。用[两次定位记录](docs/learning-paths.md#gnss-axis-order)检查小车向东行驶时，轨迹为什么指向北方。 |
| **KISS-ICP** | PRBonn | [GitHub](https://github.com/PRBonn/kiss-icp) | 基于迭代最近点（ICP）算法，从激光雷达点云序列估计运动轨迹。 |
| **evo** | Michael Grupp | [GitHub](https://github.com/MichaelGrupp/evo) | 绘制里程计和 SLAM 轨迹，对照参考轨迹计算绝对与相对位姿误差。 |
| **VINS-Mono** | 香港科技大学 | [GitHub](https://github.com/HKUST-Aerial-Robotics/VINS-Mono) | 用单目图像和 IMU 数据估计位姿。可从 [EuRoC 启动文件](https://github.com/HKUST-Aerial-Robotics/VINS-Mono/blob/90dabb5ec79946ae42fd2e1e91d4e69aabe1e25d/vins_estimator/launch/euroc.launch)找到对应的[相机和 IMU 配置](https://github.com/HKUST-Aerial-Robotics/VINS-Mono/blob/90dabb5ec79946ae42fd2e1e91d4e69aabe1e25d/config/euroc/euroc_config.yaml)。 |
| **VINS-Fusion** | 香港科技大学 | [GitHub](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion) | 支持单目加 IMU、双目加 IMU，也能仅用双目图像估计位姿。用 [EuRoC 配置对照表](docs/learning-paths.md#vins-euroc-inputs)检查录包是否缺少所需话题。 |
| **LIO-SAM** | Tixiao Shan 等 | [ROS 1](https://github.com/TixiaoShan/LIO-SAM) · [ROS 2](https://github.com/TixiaoShan/LIO-SAM/tree/ros2) | 融合激光雷达点云与 IMU 数据估计轨迹并建图。两个分支的示例雷达型号和话题不同，可先[核对录包字段](docs/learning-paths.md#lio-sam-fields)，排查扫描运动畸变校正被停用的原因。 |
| **StrataSLAM** | EasyNavigation | [GitHub](https://github.com/EasyNavigation/StrataSLAM) | 面向 ROS 2 Jazzy 和 Lyrical 的多楼层 SLAM。按楼层生成子地图，再离线融合成全局地图。上游提供双层建筑仿真 rosbag 建图教程。Apache-2.0。 |
| **FAST_LIO** | 港大MARS实验室 | [GitHub](https://github.com/hku-mars/FAST_LIO) | 计算高效且鲁棒的LiDAR惯性里程计，港大MARS实验室代表作。 |
| **FAST-LIVO2** | 港大MARS实验室 | [GitHub](https://github.com/hku-mars/FAST-LIVO2) | 快速、直接的LiDAR-惯性-视觉里程计，多传感器紧耦合方案。 |
| **R3LIVE** | 港大MARS实验室 | [GitHub](https://github.com/hku-mars/r3live) | 鲁棒、实时的RGB彩色LiDAR-惯性-视觉紧耦合状态估计与建图。 |
| **小觅 MYNT EYE S SDK（Standard）** | 小觅智能（Slightech） | [GitHub](https://github.com/slightech/MYNT-EYE-S-SDK) | 用[双目校正示例](https://github.com/slightech/MYNT-EYE-S-SDK/blob/78bbe8c2d69a71c42503fbf53173162b8279e765/samples/get_stereo_rectified.cc)读取 Standard 系列相机校正后的左右图像。 |
| **小觅 MYNT EYE D SDK（Depth）** | 小觅智能（Slightech） | [GitHub](https://github.com/slightech/MYNT-EYE-D-SDK) | 从 Depth 系列相机获取彩色图和深度图。若有深度却收不到右图，先[核对图像流模式](docs/learning-paths.md#mynt-eye-stereo)。 |
| **宇树科技4D LiDAR SLAM** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/point_lio_unilidar) | 基于Point-LIO算法适配宇树L1 4D LiDAR的SLAM方案，仅使用点云与内置IMU。 |
| **Point-LIO** | 香港大学 MARS 实验室 | [GitHub](https://github.com/hku-mars/Point-LIO) | 高带宽激光惯性里程计，面向快速运动下的状态估计与建图。 |
| **InternNav** | 上海人工智能实验室（InternRobotics） | [GitHub](https://github.com/InternRobotics/InternNav) | 具身导航工具箱，基于 PyTorch、Habitat 与 Isaac Sim，提供视觉语言导航模型、训练和评测入口。 |
| **LidarView** | Kitware | [源代码](https://gitlab.kitware.com/LidarView/lidarview) | 基于 ParaView 的激光雷达数据可视化工具。5.3 增加 ROS 2 实时点云接入和 MCAP 读取，可查看点云、图像以及里程计或 IMU 等数据。[发布说明](https://www.kitware.com/lidarview-5-3-now-connected-to-ros2/)。 |
| **CIO-LIO** | Cionix90 | [GitHub](https://github.com/Cionix90/cio_lio) | ROS 2 激光雷达惯性里程计，将扫描匹配到局部体素地图，并逐帧发布位姿协方差，便于识别走廊等场景中约束较弱的方向。提供 C++ 和 Python 接口。Apache-2.0。 |
| **OpenCVDataflowGUI** | votecoffee | [GitHub](https://github.com/votecoffee/OpenCVDataflowGUI) | 通过可视化数据流搭建图像与点云处理流程。可选的 [ROS 2 Lyrical 集成](https://github.com/votecoffee/OpenCVDataflowGUI/blob/main/docs/ros2.md) 提供图像、点云和数据处理模块，需要单独配置 ROS Python 运行环境。项目仍在开发中，主项目采用 MIT 许可证。 |
| **ros2_openvino_toolkit** | Intel | [GitHub](https://github.com/intel/ros2_openvino_toolkit) | ROS 2 感知工具包，通过 YAML 配置目标检测、分割和关键点估计等推理流程，支持 Intel CPU、GPU 和 NPU，并可输出到 ROS 话题或 RViz。OpenVINO 2026.5.0 提供 Humble、Jazzy 和 Lyrical 发布。Apache-2.0。 |
| **NetworkX** | Aric Hagberg 等 | [GitHub](https://github.com/networkx/networkx) · [A* 文档](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.astar.astar_path.html) | 用 Python 将移动机器人的通道表示为带权图。在[栅格选路练习](docs/learning-paths.md#grid-path-cost)中调整过门时间，比较步数最少和耗时最短的路线。 |
| **Shapely** | Sean Gillies 等 | [GitHub](https://github.com/shapely/shapely) · [官方手册](https://shapely.readthedocs.io/en/stable/manual.html) | 用 Python 旋转机器人的平面轮廓，检查它与障碍物是否相交。[窄通道练习](docs/learning-paths.md#turning-footprint)演示只检查少数朝向时会漏掉的碰撞。 |
| **Nav2** | ROS Navigation 社区 | [GitHub](https://github.com/ros-navigation/navigation2) · [Jazzy 仿真入门](https://docs.nav2.org/jazzy/getting_started/index.html) | ROS 2 移动机器人导航框架，提供路径规划、控制、代价地图和行为树等组件，可与定位及建图系统集成。未安装 ROS 2 时，可用 Python [核对地图图片和栅格消息的行序](docs/learning-paths.md#nav2-grid-row-order)。[Lyrical 1.5.4](https://github.com/ros-navigation/navigation2/releases/tag/1.5.4) 移除了 Simple Action Server 的目标接收回调参数，以修复切换行为树时的抢占问题。使用该参数的自定义任务服务器需更新构造调用。 |
| **NavRl** | ahmedsleem109 | [GitHub](https://github.com/ahmedsleem109/NavRl) | 基于强化学习的多机器人通行协调实验项目。每台机器人在 Nav2 与底盘之间独立决定通行、让行或后退。提供预训练策略和 CPU 演示，作者公布了 Gazebo 仿真结果。Apache-2.0。 |
| **DWARL** | Nobleo Technology | [GitHub](https://github.com/nobleo/dwarl) | 面向差速移动机器人的实验性 Nav2 局部控制器。在 MuJoCo 中训练策略，可在 MuJoCo 或 Gazebo 中评估，再以 ONNX 部署。需自行训练，无预训练导航策略。Apache-2.0。详见[官方文档](https://nobleo.github.io/dwarl/)。 |

<a id="simulation"></a>

### 1.7 仿真、数据集与遥操作

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **Primvaria** | drscaon | [GitHub](https://github.com/drscaon/primvaria) | 机器人操作仿真的 OpenUSD 资产生成器，可生成线缆、紧固件、织物和颗粒材料，并随资产记录采样得到的尺寸和物理参数。提供 MuJoCo 与 Newton 适配层。MIT。 |
| **Gazebo Sim** | Open Robotics / Gazebo 社区 | [GitHub](https://github.com/gazebosim/gz-sim) | 机器人仿真器，提供物理、传感器和场景建模，可用于仿真移动机器人。ROS 2 版本搭配见[安装指南](https://gazebosim.org/docs/latest/ros_installation/)。Ionic 已于 2026 年 12 月停止维护，Gazebo 团队建议迁移至与 ROS 2 Lyrical 搭配的 Jetty LTS。[官方公告](https://discourse.openrobotics.org/t/60556) · Apache-2.0。 |
| **ros_gz** | Open Robotics / Gazebo 社区 | [GitHub](https://github.com/gazebosim/ros_gz) | ROS 与 Gazebo 的集成工具，包含消息桥接、仿真启动与模型生成等软件包；Apache-2.0。 |
| **botsim** | radevgit | [GitHub](https://github.com/radevgit/botsim) | 仓储移动机器人车队仿真器，支持任务调度、交通控制、充电和 LIF 布局，可无界面运行并回放。VDA 5050 3.0.1 消息支持由库提供，无 MQTT 传输。MIT。 |
| **Genesis** | Genesis-Embodied-AI | [GitHub](https://github.com/Genesis-Embodied-AI/genesis-world) | 面向机器人与具身智能学习的物理仿真平台，提供 Python 接口和多种物理求解器。 |
| **AgiBot-World** | OpenDriveLab (上海AI实验室) | [GitHub](https://github.com/OpenDriveLab/AgiBot-World) | IROS 2025最佳论文候选，面向可扩展和智能具身系统的大规模操控平台。 |
| **EmbodiedGen生成式3D世界引擎** | 地平线机器人 (Horizon Robotics) | [GitHub](https://github.com/HorizonRobotics/EmbodiedGen) | 面向具身智能的生成式3D世界引擎，将文本、图像编译为物理合理、可直接仿真的3D资产与场景，支持Isaac/MuJoCo/SAPIEN/Genesis等。 |
| **宇树科技MuJoCo仿真** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_mujoco) | 基于MuJoCo的宇树机器人仿真环境，集成unitree_sdk2，包含MJCF模型和地形生成工具。 |
| **宇树科技Isaac Lab仿真** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_sim_isaaclab) | 基于Isaac Lab的宇树机器人仿真环境，支持数据采集、回放和模型验证。 |
| **Open-TeleVision** | 多校联合 | [GitHub](https://github.com/OpenTeleVision/TeleVision) | 基于VR头显的沉浸式机器人遥操作系统，操作者通过第一视角实时控制机器人双臂完成灵巧操作。 |
| **宇树科技XR遥操作** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/xr_teleoperate) | 基于XR设备（Apple Vision Pro/Quest等）的H1/G1人形机器人遥操作系统，支持多种灵巧手。 |
| **OpenWBT人形全身遥操作** | 银河通用 & 清华大学 | [GitHub](https://github.com/GalaxyGeneralRobotics/OpenWBT) | 基于Apple Vision Pro的宇树G1/H1人形机器人全身遥操作系统，支持行走、下蹲、弯腰、抓取的真机与仿真控制。 |
| **MuJoCo** | Google DeepMind | [GitHub](https://github.com/google-deepmind/mujoco) · [4.2.0 发布说明](https://github.com/google-deepmind/mujoco/releases/tag/4.2.0) | 多关节与接触动力学仿真器，提供 C/C++、Python 接口。无需图形界面即可用 [mujoco-core](https://pypi.org/project/mujoco-core/4.2.0/) 加载模型，练习[更新臂尖坐标和保存轨迹](docs/learning-paths.md#mujoco-site-positions)。跨大版本升级请查看迁移说明。 |
| **MuJoCo Menagerie** | Google DeepMind | [GitHub](https://github.com/google-deepmind/mujoco_menagerie) | 面向 MuJoCo 的机器人模型集合，提供多种机器人 MJCF 模型与资源；各模型的来源及许可见相应目录。 |
| **Isaac Lab** | NVIDIA / Isaac Sim 社区 | [GitHub](https://github.com/isaac-sim/IsaacLab) | 基于 NVIDIA Isaac Sim 的机器人学习框架，支持强化学习、模仿学习与并行仿真；安装需满足其硬件及平台要求。 |
| **Webots** | Cyberbotics | [GitHub](https://github.com/cyberbotics/webots) | 通用机器人仿真软件，包含机器人、传感器与场景示例，适合教学、算法验证和无硬件原型开发。 |
| **LIBERO** | Bo Liu、Yifeng Zhu 等 | [GitHub](https://github.com/Lifelong-Robot-Learning/LIBERO) | 面向多任务与终身机器人学习的操作基准，提供任务套件、遥操作演示数据入口和训练评估代码。 |
| **Isaac ROS** | NVIDIA | [文档](https://nvidia-isaac-ros.github.io/) \| [GitHub](https://github.com/NVIDIA-ISAAC-ROS) | GPU 加速的 ROS 2 机器人软件包生态，可尝试视觉 SLAM、三维重建、感知与遥操作。5.0 于 2026-09-21 发布，新增 AI 编程助手技能并迁移至 ROS 2 Lyrical；属于已有项目的新版本。 |
| **LeLab** | Hugging Face | [GitHub](https://github.com/huggingface/leLab) | LeRobot 官方浏览器界面，整合机械臂校准、遥操作、数据采集、训练、策略运行和回放；可在本机浏览数据集，Apache-2.0。 |
| **robot-data-diff** | yafetashenafi790-lgtm | [GitHub](https://github.com/yafetashenafi790-lgtm/robot-data-diff) | LeRobot 数据集版本比较 CLI，支持 v2.1 / v3.0、本地目录或 Hugging Face 仓库，报告 episode 增删改、统计及 schema 差异并生成 HTML；CPU 运行，不下载视频，Apache-2.0。 |
| **ros2_pulse** | TanayK07 | [GitHub](https://github.com/TanayK07/ros2_pulse) | Linux 上基于 tracetools 钩子的 ROS 2 话题频率与节点监测工具，提供端点计数和诊断输出。0.9 系列可按 DDS 域区分话题频率，支持对多机器人或多仿真环境分别监测。详见[官方发布](https://github.com/TanayK07/ros2_pulse/releases/tag/v0.9.3)及[发行版说明](https://discourse.openrobotics.org/t/60453)。 |
| **R4R（Renormalization for Robotics）** | Youran Sun、Jiaxuan Guo、Xingyu Ren、Chugang Yi、Haizhao Yang | [GitHub](https://github.com/WhymustIhaveaname/R4R) | 研究仿真频率与分辨率对 sim-to-real 的影响，提供有限频率下的 PD 阻尼与惯量修正及实验代码，涵盖刚体控制、绳索和水下游动。[论文](https://arxiv.org/abs/2607.24079)。 |
| **Elastra** | Youran Sun、Chugang Yi、Xingyu Ren、Haizhao Yang | [GitHub](https://github.com/WhymustIhaveaname/elastra) | MuJoCo 弹性表面仿真框架，可模拟床垫、蹦床等受力会下陷回弹的支撑面，并用真实床垫的载荷曲线验证；附带在弹性表面上训练机器人（如 Unitree G1 起身）的示例。[论文](https://arxiv.org/abs/2611.15112)。 |

<a id="tools"></a>

### 1.8 SDK、工具、DIY创客与资源

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **宇树科技机器人SDK2** | 宇树科技 (Unitree) | [C++](https://github.com/unitreerobotics/unitree_sdk2) \| [Python](https://github.com/unitreerobotics/unitree_sdk2_python) | 宇树科技新一代机器人SDK，基于CycloneDDS，支持Go2/B2/H1/G1等机器人的开发与控制。 |
| **unitree_ros（ROS 1 模型与仿真）** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_ros) · [机型索引](https://github.com/unitreerobotics/unitree_ros/blob/master/robots/README.md) | 可在 RViz 查看 Go1、Go2 模型，在 Gazebo 中仿真关节控制。Go1 真机通信见子模块 [unitree_ros_to_real](https://github.com/unitreerobotics/unitree_ros_to_real)，其中 [state_sub](https://github.com/unitreerobotics/unitree_ros_to_real/blob/b989870124913091fbe75e0dcfb047eb4ca00a09/unitree_legged_real/src/exe/state_sub.cpp) 订阅 `high_state` 和 `low_state`。 |
| **unitree_ros2（ROS 2 通信）** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_ros2) | 可直接用 ROS 2 消息读取 Go2、B2 的状态。查看机身位置和速度可参考 [read_motion_state](https://github.com/unitreerobotics/unitree_ros2/blob/668d1ec5a05d1c38d3306bdca7d59f2ba3581a88/example/src/src/read_motion_state.cpp)，查看 IMU 和电机数据可参考 [read_low_state](https://github.com/unitreerobotics/unitree_ros2/blob/668d1ec5a05d1c38d3306bdca7d59f2ba3581a88/example/src/src/read_low_state.cpp)。 |
| **unitree_guide（四足机器人控制教程）** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_guide) | 在 Gazebo 中练习从站立切换到小跑。按[仿真依赖说明](https://github.com/unitreerobotics/unitree_guide/blob/fdf4d23de6affe8ee38fb4d892f61053fa1fcbcb/README.md#dependencies)准备 `unitree_ros`，从 `unitree_ros_to_real` 中只取消息包 `unitree_legged_msgs`，无需引入真机包 `unitree_legged_real`。 |
| **超迷你机械臂机器人项目** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/Dummy-Robot) | 视频介绍：[【自制】我造了一台 钢 铁 侠 的 机 械 臂 ！【硬核】](https://www.bilibili.com/video/BV12341117rG) |
| **MiniRover火星车** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/MiniRover-Hardware) | 自制火星车的开源资料。 |
| **X-Bot智能机械臂写字机器人** | 稚晖君 (peng-zhihui) | [原仓库（404）](https://github.com/peng-zhihui/X-Bot) | 基于 CoreXY 结构的写字机器人。2026-11-22 核查时原仓库未公开可访问，暂未找到作者的替代入口。 |
| **ONE-Robot独轮机器人** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/ONE-Robot) | 基于IMU和STM32的独轮自平衡机器人。 |
| **ElectronBot迷你桌面机器人** | 稚晖君 (peng-zhihui) | [项目主页](https://github.com/peng-zhihui/ElectronBot) | 非常小巧的桌面机器人。 |
| **解魔方机器人** | 动力老男孩 | [项目主页](http://www.diy-robots.com/?page_id=46) | 基于乐高的解魔方机器人。 |
| **XLeRobot低成本双臂家用机器人** | 王高天 (Rice University) | [GitHub](https://github.com/Vector-Wangel/XLeRobot) | 约660美元的开源双臂移动家用机器人，兼容LeRobot生态，含3D打印硬件、仿真环境与VR/键盘/手柄遥操作，数小时可组装。 |
| **基于树莓派的目标识别与追踪** | 云飞机器人实验室（automaticdai） | [GitHub](https://github.com/automaticdai/rpi-object-detection) | 用 USB 摄像头或树莓派相机模块采集画面，点击目标颜色后追踪最大色块的中心。可先用[红色标记练习](docs/learning-paths.md#pi-red-marker)检查取色范围是否包含背景。 |
| **RoboWiki (云飞机器人中文百科)** | 云飞机器人实验室 | [GitHub](https://github.com/yfrobotics/robowiki) | 机器人领域的维基百科（公共知识编辑）。 |
| **Awesome-Robotics-Foundation-Models** | robotics-survey | [GitHub](https://github.com/robotics-survey/Awesome-Robotics-Foundation-Models) | 机器人基础模型研究论文和项目汇总，包括RT-1、RT-2、OpenVLA等。 |
| **awesome-3dcv-papers-daily** | 3D视觉工坊 | [GitHub](https://github.com/qxiaofan/awesome-3dcv-papers-daily) | 主要记录计算机视觉、VSLAM、点云、结构光、机械臂抓取、三维重建、深度学习、自动驾驶等前沿paper与文章。 |
| **Reachy Mini SDK** | Pollen Robotics | [GitHub](https://github.com/pollen-robotics/reachy_mini) | 桌面交互机器人的 SDK，提供动作、摄像头、音频与 AI 应用开发入口，并支持 MuJoCo 仿真；该链接主要收录软件。 |
| **PythonRobotics** | Atsushi Sakai 等 | [GitHub](https://github.com/AtsushiSakai/PythonRobotics) | 以 Python 示例和配套讲解展示定位、路径规划及控制等机器人算法，适合学习原理和运行可视化实验。 |
| **RobotPy WPIMath** | RobotPy Development Team | [GitHub](https://github.com/robotpy/mostrobotpy) | 在 Python 中将差速底盘速度换算成左右轮速，再从限速后的轮速[反算转弯半径](docs/learning-paths.md#differential-wheel-limits)。 |
| **simple-pid** | Martin Lundberg | [GitHub](https://github.com/m-lundberg/simple-pid) · [使用指南](https://simple-pid.readthedocs.io/en/latest/user_guide.html) | Python PID 控制器，可分别查看比例、积分和微分项。用[轮速控制练习](docs/learning-paths.md#pid-wheel-speed-limits)观察输出限幅怎样影响积分项。 |
| **Intrinsic Core** | Intrinsic | [GitHub](https://github.com/intrinsic-ai/intrinsic-core) | 2026-09-22 宣布开源的机器人本地运行时与 SDK，包含实时控制、运动规划、抓取、感知与 Gazebo 仿真服务，可用于搭建机械臂工作站。代码采用 Apache-2.0；模型及第三方组件许可分别查看。 |
| **DialoStack** | Álvaro Quintana（aquintan4） | [GitHub](https://github.com/aquintan4/DialoStack) | ROS 2 语音交互工具，支持点单信息收集、主题讲解与问答游戏；Python 状态机管理对话，LLM 负责理解与生成。支持 Gemini / Ollama、麦克风与扬声器，以及 NAO 动作反馈；MIT 许可。 |
| **ROS 2 Task Resilience** | dlanov | [GitHub](https://github.com/dlanov/ros2-task-resilience) | 任务持久化与进程重启恢复的实验开发者预览，提供 SQLite 状态存储和无需硬件的 Nav2 演示。测试环境为 WSL2 / Ubuntu 24.04 / ROS 2 Jazzy；未实现取消集成或自动重试，Apache-2.0 许可。 |
| **PlanSys2** | PlanSys2 / Francisco Martín 等 | [GitHub](https://github.com/PlanSys2/ros2_planning_system) | ROS 2 PDDL 任务规划与执行框架；2026-10-21 公告发布 4.0.0，默认采用 Kairos 规划器与 STN 行为树构建器。Humble、Jazzy、Kilted、Lyrical 二进制包随后续 sync 提供；Apache-2.0。 |
| **Kairos** | PlanSys2 | [GitHub](https://github.com/PlanSys2/kairos) | C++20 时序与数值 PDDL 规划器，可独立作为命令行工具或 C++ 库使用，无需 ROS；提供规划、PDDL 检查与计划验证入口，PlanSys2 集成进度见官方公告；Apache-2.0。 |
| **DendROS** | mlisi1 | [GitHub](https://github.com/mlisi1/DendROS) | ROS 2 终端日志工具，为节点组着色，支持实时 launch 日志搜索、过滤与崩溃高亮。基于 Python 3 / Bash，当前 shell 集成仅支持 Bash；作者使用 Jazzy 开发测试，MIT 许可。 |
| **OpenRUA** | terminalworld | [GitHub](https://github.com/terminalworld/OpenRUA) | 研究编码智能体如何通过原生 ROS 2 接口操作机器人，提供仿真和真机实验资料，以及[交互演示与文档](https://openrua.sh/)。Apache-2.0。 |
| **Robot Skill Hub** | Superfast Robotics | [GitHub](https://github.com/Superfast-Robotics/robot-skill-hub) | 面向智能体的机器人代码示例与环境准备配方索引，提供固定提交、校验和与上游许可信息。Python CLI 可获取固定版本的源码文件或准备受支持的配方。Hub 代码采用 MIT 许可，各引用资源沿用上游许可。 |
| **Mobile ROS** | hoyadong1 | [GitHub](https://github.com/hoyadong1/mobile-ros) | Android 端 ROS 2 调试应用，可查看话题、传感器和日志，支持 rosbridge、DDS 与 Zenoh。作者使用 Gazebo 中的 TurtleBot3 与 Nav2 测试；Apache-2.0。 |
| **VizMini2** | VizMini2 | [GitHub](https://github.com/VizMini2/VizMini2) | Android、Linux 和 Windows 上的 ROS 2 可视化工具，提供类似 RViz 的 3D 视图、仪表盘和曲线图，支持 DDS、Zenoh 与 Foxglove Bridge。[v1.1.0](https://github.com/VizMini2/VizMini2/releases/tag/v1.1.0) 以 Apache-2.0 开源。 |
| **Unified Teleop XR (UTXR)** | LiBinZyu | [GitHub](https://github.com/LiBinZyu/unified-teleop-xr) | 将 XR 头显、控制器和手部追踪数据通过 CycloneDDS 发布为 ROS 2 话题，可用作机器人遥操作输入。[发布页](https://github.com/LiBinZyu/unified-teleop-xr/releases/tag/v0.1.1)提供 Quest 和 PICO 安装包。MIT。 |
| **ros-mobile-bridge** | AuriLabs | [GitHub](https://github.com/AuriLabsTech/ros-mobile-bridge) | 面向 JavaScript 与 TypeScript 应用的 ROS 2 协议适配库，支持 Foxglove WebSocket 与 rosbridge，可用于开发自定义状态面板。Apache-2.0。 |
| **robot_stream** | robot-stream | [GitHub](https://github.com/robot-stream/robot_stream) | ROS 2 Humble 网关与 Flutter/Dart 软件包，提供 WebRTC/WHEP 视频、遥测及 Nav2 导航界面。包含参考应用，BSD-3-Clause。 |
| **rqt_execution_flow** | nivednivu1997 | [GitHub](https://github.com/nivednivu1997/rqt_execution_flow) | ROS 2 Jazzy 的 rqt 插件，以调用树查看动作目标与服务调用的状态，支持记录和回放。服务调用可视化需要启用 service introspection；Apache-2.0。 |
| **RViz Scene Lighting** | Raptor-zip | [GitHub](https://github.com/Raptor-zip/rviz-scene-lighting) | RViz2 显示插件，为标记和模型提供固定在场景中的六向照明。上游已验证 ROS 2 Humble，Jazzy 运行验证待完成。MIT。 |
| **Xacro** | Stuart Glaser、William Woodall、Robert Haschke | [GitHub](https://github.com/ros/xacro) · [官方文档](https://github.com/ros/xacro/wiki) | 用参数和宏生成 URDF 中重复出现的连杆与关节。参考[双相机支架练习](docs/learning-paths.md#xacro-mounts)，修改一个参数即可同步调整两侧位置。 |
| **Trimesh** | Michael Dawson-Haggerty 等 | [GitHub](https://github.com/mikedh/trimesh) · [官方文档](https://trimesh.org/) | 用 Python 读取和测量三角网格。导入机器人零件时，可先在本地[核对 URDF 中外观与碰撞模型的尺寸](docs/learning-paths.md#trimesh-urdf-scale)，排查 STL 缩放遗漏。 |
| **Kinetifact** | f-drakeland | [GitHub](https://github.com/f-drakeland/kinetifact) | 将 URDF 机器人描述转换为 GLB，并用 glTF 的 KHR_interactivity 扩展保存关节行为。v0.1.0 支持带限位的旋转关节和移动关节。Apache-2.0。 |
| **RobotCAD** | drfenixion | [GitHub](https://github.com/drfenixion/freecad.robotcad) | FreeCAD 机器人设计工作台，支持机械和电子组件建模、物料清单与功耗预算，并可导出 ROS 2 软件包。[v12.11.0](https://github.com/drfenixion/freecad.robotcad/releases/tag/v12.11.0) 新增供 AI 客户端调用的 MCP 接口。[v12.11.1](https://github.com/drfenixion/freecad.robotcad/releases/tag/v12.11.1) 修复 FreeCAD 26.3 及以上版本调用 MCP 工具时的进程崩溃。LGPL 2.1。 |
| **Robot Monitor** | PhysicalFleet | [GitHub](https://github.com/PhysicalFleet/robot_monitor) | ROS 2 实时健康监控工具，在浏览器中查看节点、话题、进程和诊断信息，并提示 QoS 不匹配、话题停更和进程资源占用异常。提供演示模式。Apache-2.0。 |
| **tf2_shm** | Maik13579 | [GitHub](https://github.com/Maik13579/tf2_shm) | 在同一 Linux 主机上共享 ROS 2 坐标变换历史。监听器接收 TF 消息，C++ 和 Python 客户端直接读取共享内存。动态变换须按各子坐标系的时间戳顺序发布。Apache-2.0。 |
| **shmem_buffer_backend** | dskkato | [GitHub](https://github.com/dskkato/shmem_buffer_backend) | ROS 2 的 CPU 共享内存后端，用于在同机进程间共享大尺寸 `rosidl::Buffer` 数据。[ROS Index](https://index.ros.org/p/shmem_buffer_backend/) 列出 Lyrical 软件包，新包名为 `shmem_buffer_backend`，旧包名 `shared_buffer_backend` 已弃用。Apache-2.0。 |
| **ros2gen** | ydkishore30 | [GitHub](https://github.com/ydkishore30/ros2gen) | ROS 2 软件包构建文件同步工具，从 C++ 和 Python 节点及消息、服务、动作定义生成或更新 `CMakeLists.txt`、`package.xml` 和 `setup.py`，可在 CI 中检查文件是否同步。上游目标为 Humble 和 Jazzy。Apache-2.0。 |
| **nav2_dynamic_footprint** | DavidG-Develop | [GitHub](https://github.com/DavidG-Develop/nav2_dynamic_footprint) | ROS 2 组件和独立节点，根据 URDF 碰撞几何与 TF 计算平面凸包，随关节运动更新 Nav2 代价地图中的机器人轮廓。Apache-2.0。 |
| **Physical AI Rover** | eldolor | [GitHub](https://github.com/eldolor/physical-ai-rover) | 面向室内物品搜寻的移动机器人原型，使用 ROS 2 Humble 和 Nav2 进行导航。作者报告已在真实住宅中完成自主勘察，实机搜寻尚待验证。主项目采用 AGPL-3.0-only。 |
| **ros2_shm_sensor_transport** | Maik13579 | [GitHub](https://github.com/Maik13579/ros2_shm_sensor_transport) | 在同一台 Linux 主机上通过 POSIX 共享内存在 ROS 2 进程间传输图像和点云，元数据仍走 ROS 中间件。提供 C++、Python 接口和 RViz 显示插件。负载仍需要复制，慢订阅者可能丢帧。Apache-2.0。 |
| **rosbag2** | ROS 2 社区 | [GitHub](https://github.com/ros2/rosbag2) | ROS 2 官方录制与回放工具。可按话题录制消息，用 `ros2 bag info` 核对记录内容，再回放给节点。[Jazzy 的 MCAP 存储插件](https://index.ros.org/p/rosbag2_storage_mcap/)。 |
| **Rosbags** | Ternaris | [官方文档](https://ternaris.gitlab.io/rosbags/) · [GitLab](https://gitlab.com/ternaris/rosbags) | 无需安装 ROS 即可用 Python 读写 ROS 1 和 ROS 2 录包。用 [AnyReader](https://ternaris.gitlab.io/rosbags/topics/highlevel.html) 按话题[读取 MCAP 消息](docs/learning-paths.md#rosbags-offline)，或用内置消息定义[排查深度图错位](docs/learning-paths.md#ros-image-step)。 |
| **bagwatch** | subhapradeep | [GitHub](https://github.com/subhapradeep/bagwatch) | 使用 Python 离线审计 ROS 2 MCAP 录包，可检查传感器数据中断和话题时序异常，并顺序扫描缺少摘要的录包。无需 ROS 2 运行时。MIT。 |
| **RoboFACTS** | Lorite | [GitHub](https://github.com/Lorite/robofacts) \| [文档](https://lorite.github.io/robofacts/) | 声明式机器人实验框架，可定义实验变量、记录要求和验证条件，并规划试次、检查记录及统计合格试次。提供纯 Python 后端和 ROS 2 Humble 后端。Apache-2.0。 |
| **MCAP CLI** | Foxglove / MCAP 社区 | [官方文档](https://mcap.dev/guides/cli) | 直接检查本地 MCAP 文件的频道、消息数、时长与压缩信息。适合收到录包后先核对内容，再决定如何分析。 |
| **ros2_tracing** | ROS 2 社区 | [GitHub](https://github.com/ros2/ros2_tracing) | 在 Linux 上用 `ros2 trace` 采集 ROS 2 节点、执行器和订阅回调等运行事件。可按 [Jazzy 路线](docs/learning-paths.md#ros2-callback-tracing)练习。 |
| **tracetools_analysis** | ros-tracing 社区 | [GitHub](https://github.com/ros-tracing/tracetools_analysis) | 将 ROS 2 跟踪数据转换成可查询的数据表，并用示例笔记本分析订阅回调耗时。选择与 ROS 2 发行版匹配的分支。 |
| **RobotPerf** | RobotPerf 社区 | [GitHub](https://github.com/robotperf/benchmarks) | 以 ROS 2 为基线的机器人性能基准套件，按感知、定位、控制、操作和导航组织工作负载，可用于比较计算平台或配置。Apache-2.0。 |
| **pnc-diag-mcp** | VictorLiu0725 | [GitHub](https://github.com/VictorLiu0725/pnc-diag-mcp) | 只读的离线 ROS bag 检查工具，可检查 MCAP、DB3 和 ROS 1 bag 的话题频率与时间间隔。提供 Python CLI 和 MCP 接口，无需安装 ROS 2；Apache-2.0。 |
| **PlotJuggler** | PlotJuggler 社区 | [GitHub](https://github.com/PlotJuggler/PlotJuggler) | 机器人时序数据可视化工具，可比较遥测曲线和派生序列。[4.2.0](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) 新增内置日志面板与状态切换视图；主仓库采用 MPL-2.0。 |
| **ros2-snapshot** | fitzyracing1 | [GitHub](https://github.com/fitzyracing1/ros2-snapshot) | 将运行中的 ROS 2 图保存为 YAML，记录节点、话题、QoS、服务、动作和参数，可在没有 ROS 2 的环境中离线比较快照。作者在 Humble 和 Jazzy 容器中用示例节点做过 CI 验证。MIT。 |
| **ROS F.A.I.R.y** | mlisi1 | [GitHub](https://github.com/mlisi1/ros_fairy) | ROS 2 Jazzy 外场任务记录工具，将 rosbag2 录制文件、环境元数据及录制质量报告归档为带校验和的 RO-Crate。Apache-2.0。 |
| **SensorScope** | Vishal Gaud | [GitHub](https://github.com/ilovevampire/sensorscope) | ROS 2 Jazzy 传感器可视化与分析工具，可实时查看 IMU、激光雷达、GPS 和里程计数据，并离线分析录制的 ROS bag。Apache-2.0。 |
| **Rovant** | Octaboom AI | [GitHub](https://github.com/octaboomai/Rovant) | ROS 2 Humble 桌面 IDE，整合代码编辑、colcon 构建、URDF/Xacro 预览与 rosbridge 遥测。[v0.2.5](https://github.com/octaboomai/Rovant/releases/tag/v0.2.5) 提供 Ubuntu 和 Windows 安装包，Windows 上的 ROS 2 依赖 WSL 2。Apache-2.0。 |
| **py_trees** | Daniel Stonier、Naveed Usmani、Michal Staniaszek | [GitHub](https://github.com/splintered-reality/py_trees) · [官方文档](https://py-trees.readthedocs.io/en/devel/) | 用 Python 编写和测试机器人的任务决策逻辑。通过[巡逻与拍照练习](docs/learning-paths.md#py-trees-selector)，检查行为树是否重新评估高优先级的请求。 |
| **BTick** | Sherif Fathey | [应用](https://github.com/SherifFathey/btick_app) \| [ROS 2 集成](https://github.com/SherifFathey/btick) | ROS 2 行为树调试工具，可查看树及子树的运行状态，并可视化编辑 BehaviorTree.CPP v4 XML。[文档](https://sheriffathey.github.io/btick_docs/)；Apache-2.0。 |
| **Awesome Embodied AI** | fendouai / BotsTest | [GitHub](https://github.com/fendouai/awesome-embodied-ai) | 英中双语机器人与具身智能资源清单，按硬件、软件、模型、数据集和评测等方向分类，并公开收录与排序规则；资源清单不代表所列项目均开源或已完成复现。 |

[↑ 返回顶部](#top)

---

<a id="embedded"></a>

## 🔌 2. 嵌入式系统 · Embedded Systems

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **Step-Scope** | mohamedeyaad | [GitHub](https://github.com/mohamedeyaad/Step-Scope) | 基于惯性传感器和力敏电阻的可穿戴鞋垫原型，使用 ROS 2 Jazzy 可视化足底压力和步态阶段，提供录制数据回放。MIT。 |
| **PocketLCD: 带充电宝功能的便携显示器** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/PocketLCD) | 介绍视频：[【自制】你的下一个显示器，可能是个充电宝？？](https://www.bilibili.com/video/BV17D4y1X7AT) |
| **L-ink电子墨水屏NFC智能卡片** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/L-ink_Card) | 为了解决个人使用IC卡时遇到的一些痛点设计的一个迷你NFC智能卡片，基于STM32L051和ST25DV。 |
| **低成本激光投射虚拟键盘的设计制作** | 陈世凯 (CSK) / RoboPeak | [GitHub](https://github.com/robopeak/laserkbd) · [坐标变换源码](https://github.com/robopeak/laserkbd/blob/9ffdbc26cda9eafb702c4f8a20b2c8e9b4c51998/laser_kbd_neo/src/cvpositionest.cpp#L24-L58) | 用标定点求单应矩阵，把图像中的指尖位置映射到键盘平面。参阅作者的[原理和硬件](https://www.csksoft.net/blog/post/lowcost.laserkbd_part1.html)与[算法实现](https://www.csksoft.net/blog/post/lowcost.laserkbd_part2.html)。 |
| **自制低成本3D激光扫描测距仪** | 陈世凯 (CSK) / RoboPeak | [GitHub](https://github.com/robopeak/rp-3d-scanner) · [Google Code 归档](https://code.google.com/archive/p/rp-3d-scanner/) | 从相机图像提取光斑中心，用三角测距生成点云。可先做[单像素偏移练习](docs/learning-paths.md#robopeak-pixel-shift)，再读作者的[原理分析](https://www.csksoft.net/blog/post/lowcost_3d_laser_ranger_1.html)和[实现与标定](https://www.csksoft.net/blog/post/lowcost_3d_laser_ranger_2.html)。 |
| **NixieClock辉光管时钟** | Blanboom | [GitHub](https://github.com/blanboom/NixieClock) | 支持蓝牙 4.0 的辉光管时钟。 |
| **3D8 光立方** | Weihong Guan（aGuegu） | [作者源码](https://github.com/aguegu/dot-matrix) · [Arduino 示例](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/drvdm_3d8/examples/AnimationBasic/AnimationBasic.ino) | 8 × 8 × 8 LED 光立方。用 `setDot` 设置单个亮点，调用 `display` 刷新显示。可先在电脑上[核对帧缓冲区位序](docs/learning-paths.md#cube-3d8-bit-order)，排查 z 轴镜像。 |
| **Gameduino 2/3** | James Bowman（Excamera） | [Arduino 库安装指南](https://excamera.com/sphinx/gameduino2/code.html) · [源码](https://github.com/jamesbowman/gd2-lib) | 用 Arduino 扩展板显示文字和图片、读取触摸输入。先用[无需存储卡的示例](https://excamera.com/sphinx/gameduino2/faq.html)测试显示和触摸，再[从 microSD 加载示例图片](docs/learning-paths.md#gameduino-jpeg)。另有云飞机器人实验室参与翻译的 [Gameduino 2 中文手册（PDF）](https://excamera.com/files/gd2book_cn.pdf)。 |
| **妖姬 – 增强现实电子植物** | 云飞机器人实验室 | [GitHub](https://github.com/automaticdai/arduino-yaoji) | 妖姬是云飞实验室在极客大赛中的48小时极限创作作品。妖姬是一款概念式的互动电子植物，采用了Arduino + Android的方案，融合了信息与物理的概念式作品。 |
| **YF Smart Home** | 云飞机器人实验室 | [GitHub](https://github.com/yfrobotics/yf-home-iot) | 云飞智能家居项目旨在探索新的智能家居系统解决方案。 |
| **树莓派环境监测站** | 云飞机器人实验室（automaticdai） | [GitHub](https://github.com/automaticdai/rpi-environmental-sensing) | 用树莓派 Zero W 采集室内外温湿度与颗粒物浓度。对照 [PMS7003 解码练习](docs/learning-paths.md#pms7003-fields)，核实 MQTT 话题发布的是哪一组 PM2.5 读数。 |
| **ESP32-DevKitC V4** | 乐鑫科技 (Espressif) | [开发板手册](https://docs.espressif.com/projects/esp-dev-kits/zh_CN/latest/esp32/esp32-devkitc/user_guide.html) | 接入传感器前查阅 J1、J3 排针表并核对板载模组。搭载 ESP32-WROVER 系列模组的版本将 GPIO16 和 GPIO17 留作内部使用。 |
| **ESP-IDF** | 乐鑫科技 (Espressif) | [GitHub](https://github.com/espressif/esp-idf) · [ESP32 入门](https://docs.espressif.com/projects/esp-idf/zh_CN/stable/esp32/get-started/index.html) | 乐鑫官方固件开发框架。可先用[分区表工具](docs/learning-paths.md#esp32-partitions)离线检查传感器配置扩容后应用程序的起始地址。 |
| **pySerial** | Chris Liechti | [GitHub](https://github.com/pyserial/pyserial) · [串口 API](https://pyserial.readthedocs.io/en/latest/pyserial_api.html) | 用 Python 读写串口。通过[编码器回环练习](docs/learning-paths.md#serial-encoder-lines)检验接收程序能否还原分两次读到的计数，无需连接控制板。 |
| **python-can** | python-can 贡献者 | [GitHub](https://github.com/hardbyte/python-can) · [虚拟总线](https://python-can.readthedocs.io/en/stable/interfaces/virtual.html) | 用 Python 收发和过滤 CAN 报文。连接关节驱动器前，可在虚拟总线上[检查接收程序是否混入扩展帧](docs/learning-paths.md#can-standard-id-filter)。 |
| **cantools** | Erik Moqvist 等 | [GitHub](https://github.com/cantools/cantools) · [文档](https://cantools.readthedocs.io/) | 按 DBC 定义把 CAN 报文中的字节解码成信号。用[关节电流练习](docs/learning-paths.md#can-signed-current)比较原始整数和换算后的安培数，无需 CAN 适配器。 |
| **LicheeRV开发板项目** | 矽速科技 (Sipeed) | [GitHub](https://github.com/sipeed/LicheeRV-Nano-Build) | LicheeRV-Nano的构建项目和开发工具。 |
| **MaixPy** | 矽速科技（Sipeed） | [GitHub](https://github.com/sipeed/MaixPy) | 面向 MaixCAM 系列的 Python 边缘视觉与 AI 开发工具；K210 的 MicroPython 版本属于 MaixPy-v1。 |

[↑ 返回顶部](#top)

---

<a id="arch-os"></a>

## ⚙️ 3. 处理器架构及操作系统 · Architecture & OS

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **香山（XiangShan）开源处理器** | 中科院计算所 | [GitHub](https://github.com/OpenXiangShan/XiangShan) | 香山是一款开源的高性能 RISC-V 处理器。 |
| **RT-Thread** | Bernard Xiong | [GitHub](https://github.com/RT-Thread/rt-thread) | RT-Thread诞生于2006年，是一款以开源、中立、社区化发展起来的物联网操作系统。 |
| **TobudOS（原 TencentOS Tiny 开源项目）** | 开放原子开源基金会孵化，腾讯捐赠 | [内核源码](https://atomgit.com/tobudos/kernel) · [开发文档](https://atomgit.com/tobudos/Document) | 面向物联网终端的实时操作系统。为传感器节点选型时，可查[芯片与硬件适配](https://atomgit.com/tobudos/ChipAdaptation)，接入网络时可查[物联网组件与示例](https://atomgit.com/tobudos/IoTComponentsAndSolutions)。旧 GitHub 仓库提供[更名和迁移说明](https://github.com/OpenAtomFoundation/TobudOS)。 |
| **AimRT** | AimRT | [GitHub](https://github.com/AimRT/AimRT) | AimRT 是一个面向现代机器人领域的运行时开发框架。 它基于 Modern C++ 开发，轻量且易于部署，在资源管控、异步编程、部署配置等方面具有更现代的设计。AimRT 致力于整合机器人端侧、边缘端、云端等各种部署场景的研发。 它服务于现代基于人工智能和云的机器人应用，提供完善的调试和性能分析工具链，以及良好的可观测性支持。AimRT 还提供了全面的插件开发接口，具有高度可扩展性。 它与 ROS2、HTTP、Grpc 等传统机器人生态系统或云服务生态系统兼容，并支持对现有系统的逐步升级。 |
| **OpenHarmony** | 华为/开放原子基金会 | [Gitee](https://gitee.com/openharmony) | 面向全场景智能终端的开源分布式操作系统，支持从嵌入式设备到手机等多种形态，已广泛应用于IoT和机器人产品。 |

[↑ 返回顶部](#top)

---

<a id="ml"></a>

## 🧠 4. 机器学习 · Machine Learning

| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |
| :--- | :--- | :---: | :--- |
| **UnifoLM世界模型** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unifolm-world-model-action) | 宇树科技开源的世界模型-动作架构(UnifoLM-WMA)，支持跨多种机器人形态的通用学习。 |
| **UnifoLM VLA** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unifolm-vla) | 面向通用人形机器人操作的视觉-语言-动作大模型(UnifoLM-VLA)。 |
| **unitree_IL_lerobot** | 宇树科技 (Unitree) | [GitHub](https://github.com/unitreerobotics/unitree_IL_lerobot) | 基于LeRobot框架的模仿学习工具，用于G1双臂灵巧手数据的训练与测试。 |
| **scikit-learn** | scikit-learn developers | [GitHub](https://github.com/scikit-learn/scikit-learn) · [分组划分](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GroupShuffleSplit.html) | 用 Python 划分数据、训练模型和评估结果。通过[示范轨迹练习](docs/learning-paths.md#episode-split)检查同一次操作的不同帧是否同时进入训练集和验证集。 |
| **DeepSeek** | DeepSeek-AI | [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) · [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) | 查阅 V3 和 R1 各自的模型与部署说明。向离线推理服务器复制 V3 权重前，可用[分片索引练习](docs/learning-paths.md#deepseek-v3-shards)找出同时包含主模型和多词元预测模块权重的文件。 |
| **PaddleOCR** | 百度 | [GitHub](https://github.com/PaddlePaddle/PaddleOCR) | 支持100+语言的OCR工具包，提供文字检测、识别、版面分析等全流程能力，是GitHub上最受欢迎的中国AI项目之一。 |
| **ncnn** | 腾讯 | [GitHub](https://github.com/Tencent/ncnn) | 高性能神经网络推理框架，针对移动端和嵌入式设备优化，广泛应用于机器人端侧AI推理。 |
| **MNN** | 阿里巴巴 | [GitHub](https://github.com/alibaba/MNN) | 轻量级深度学习推理引擎，支持多种硬件后端，适用于移动端和边缘设备部署。 |
| **MiniCPM-o** | 面壁智能 (OpenBMB) | [GitHub](https://github.com/OpenBMB/MiniCPM-o) | Gemini 2.5 Flash级别的多模态语言模型，支持视觉、语音和全双工多模态直播，可在手机端运行。 |
| **YOLOX** | 旷视科技 (Megvii) | [GitHub](https://github.com/Megvii-BaseDetection/YOLOX) · [ONNX Runtime 示例](https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/demo/ONNXRuntime/onnx_inference.py) | 无锚点目标检测器。将检测结果叠加到机器人相机画面前，可用[坐标还原练习](docs/learning-paths.md#yolox-box-coordinates)检查图像填充位置是否与推理代码一致。 |
| **InternVL** | 上海AI实验室 | [GitHub](https://github.com/OpenGVLab/InternVL) | 开源多模态视觉-语言模型，对标GPT-4o，支持图像理解和多模态推理。 |
| **Yi** | 零一万物 (01.AI) | [GitHub](https://github.com/01-ai/Yi) | 零一万物开源大语言模型系列，从头训练，支持中英双语。 |
| **CogVLM2** | 智谱AI | [GitHub](https://github.com/THUDM/CogVLM2) | GPT4V级别的开源多模态视觉语言模型。 |
| **Step1X-Edit** | 阶跃星辰 (StepFun) | [GitHub](https://github.com/stepfun-ai/Step1X-Edit) | SOTA开源图像编辑模型，性能对标GPT-4o和Gemini 2 Flash。 |
| **TVM** | 陈天奇 | [GitHub](https://github.com/apache/tvm) | *Apache TVM* 是一个用于CPU、GPU 和机器学习加速器的开源机器学习编译器框架，旨在让机器学习工程师能够在任何硬件后端上高效地优化和运行计算。 |
| **MXNet（已归档）** | Apache MXNet 社区 | [GitHub](https://github.com/apache/mxnet) | 历史深度学习框架；官方仓库于 2023-11-17 归档，保留供旧项目维护与学习参考。 |
| **Caffe2（已归档）** | 贾扬清、Caffe2 团队 | [项目归档](https://github.com/facebookarchive/caffe2) · [预训练模型库](https://github.com/facebookarchive/models) | 维护旧版视觉推理程序时，可用 [SqueezeNet 示例](docs/learning-paths.md#caffe2-lfs)检查下载的初始化网络与预测网络是否仍是 Git LFS 指针。 |
| **PaddlePaddle** | 百度 | [GitHub](https://github.com/PaddlePaddle/Paddle) | 飞桨（PaddlePaddle）以百度多年的深度学习技术研究和业务应用为基础，集深度学习核心训练和推理框架、基础模型库、端到端开发套件、丰富的工具组件于一体，是中国首个自主研发、功能丰富、开源开放的产业级深度学习平台。 |
| **DeepVision** | 稚晖君 (peng-zhihui) | [GitHub](https://github.com/peng-zhihui/DeepVision) | 本项目实现了移动端CV算法快速验证框架，旨在提供一套通用的CV算法验证框架。框架经过本人一年多的开发和维护，目前已经完成绝大部分API的开发，实现包括实时视频流模块、单帧图像处理模块、3D场景模块、云端推理模块等众多功能。 |
| **MMDetection** | 商汤科技 | [GitHub](https://github.com/open-mmlab/mmdetection) | 商汤的目标检测工具箱及基准测试 |
| **ChatGLM** | 智谱AI | [GitHub](https://github.com/THUDM/ChatGLM-6B) | 开源双语对话语言模型，支持中英文对话。 |
| **Qwen（初代）** | 阿里云 | [GitHub](https://github.com/QwenLM/Qwen) | 通义千问初代模型的历史入口。官方 README 标明该仓库已停止积极维护，并指向后续的 [Qwen2](https://github.com/QwenLM/Qwen2) 仓库。 |
| **Baichuan** | 百川智能 | [GitHub](https://github.com/baichuan-inc/Baichuan2) | 百川智能开源大语言模型。 |
| **InternLM** | 上海AI实验室 | [GitHub](https://github.com/InternLM/InternLM) | 上海AI实验室开源的大语言模型。 |
| **Qwen2-VL** | 阿里云通义千问团队 | [Qwen2-VL-2B-Instruct 模型卡](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct) · [图像预处理配置](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct/blob/1860c46f12b7449d0f5b426a7474ab715342bc65/preprocessor_config.json) | 用视觉语言模型理解机器人相机画面。旧 GitHub 入口已跳转至 Qwen3-VL。复现旧项目时可先[核对两代模型的图像尺寸](docs/learning-paths.md#qwen-vl-camera-grid)。 |
| **Wan2.1** | 阿里巴巴 | [GitHub](https://github.com/Wan-Video/Wan2.1) | 阿里巴巴开源的高质量视频生成大模型，支持文生视频，性能对标商业顶级模型。 |
| **HunyuanVideo** | 腾讯 | [GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo) | 腾讯开源的高分辨率视频生成模型，支持文生视频和图生视频，视频质量业界领先。 |
| **ControlNet** | 张吕敏 (Lvmin Zhang) | [GitHub](https://github.com/lllyasviel/ControlNet) | 为扩散模型添加条件控制的神经网络结构，支持姿态、深度、边缘等多种控制信号，极具影响力。 |
| **AnimateDiff** | 郭宇威等 | [GitHub](https://github.com/guoyww/AnimateDiff) | 即插即用的视频动画模块，无需额外训练即可将现有图像扩散模型转化为视频生成器。 |
| **CogVideoX** | 智谱AI/清华大学 | [GitHub](https://github.com/THUDM/CogVideo) | 开源视频生成大模型，生成质量优秀，支持文生视频和图生视频。 |
| **Janus** | DeepSeek | [GitHub](https://github.com/deepseek-ai/Janus) | 统一多模态理解与生成的框架，通过解耦视觉编码解决理解与生成任务之间的冲突。 |
| **GroundingDINO** | IDEA Research | [GitHub](https://github.com/IDEA-Research/GroundingDINO) · [推理函数](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/util/inference.py#L53-L97) | 用文字描述定位相机画面中的目标。通过[阈值练习](docs/learning-paths.md#groundingdino-thresholds)排查空标签，避免给抓取候选框配错短语。 |
| **FunASR** | 阿里达摩院 | [GitHub](https://github.com/modelscope/FunASR) | 工业级端到端语音识别工具链，支持语音识别、标点恢复、说话人分离等任务。 |
| **ChatTTS** | 2noise | [GitHub](https://github.com/2noise/ChatTTS) | 专为对话设计的高质量中英文语音合成模型，支持细粒度韵律控制（停顿、笑声等）。 |
| **Kimi K2** | 月之暗面（Moonshot AI） | [GitHub](https://github.com/MoonshotAI/Kimi-K2) | 面向推理、编码和工具调用的 MoE 语言模型，含 Base 与 Instruct 模型入口。 |
| **MiniMax-M2** | MiniMax | [GitHub](https://github.com/MiniMax-AI/MiniMax-M2) | 面向编码和智能体工作流的语言模型，提供模型使用与部署说明。 |
| **GLM-4.6V** | 智谱AI (Z.ai) | [GitHub](https://github.com/zai-org/GLM-V) | 多模态视觉推理大模型，支持思维链推理与可扩展强化学习，含106B-A12B云端版与9B-Flash端侧版。 |
| **Hunyuan3D-2.1** | 腾讯混元 | [GitHub](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 首个生产级开源3D资产生成模型，支持图像到高保真3D+PBR材质，含完整训练代码与权重。 |
| **HunyuanWorld** | 腾讯混元 | [GitHub](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) | 首个开源、可仿真、沉浸式3D世界生成模型，从文本或图像生成可交互的3D场景。 |

[↑ 返回顶部](#top)

---

<details>
<summary><strong>📌 收录与使用说明</strong></summary>

收录不等于代码、权重、数据和硬件均采用同一开源许可。使用前请查看对应仓库的 LICENSE、模型卡和授权说明。历史条目尚未逐项重新核实，本轮核查范围见 [本期精选](#weekly)。

</details>

<a id="credits"></a>

## 🤝 推荐与收录

如果你发现了适合本清单的机器人、具身智能、嵌入式系统或 AI 项目，欢迎通过 [Issue](https://github.com/ShuaixinHuang/awesome-robotics/issues) 推荐，或提交 Pull Request 将项目加入清单，一起完善这份资源合集。


<div align="center">

**发现好项目，一起完善这份清单。**

[参与贡献](#credits) · [本期精选](#weekly) · [返回顶部 ↑](#top)

</div>
