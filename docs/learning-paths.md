# 机器人实践路线

按目标选择最短路径。先用示例或已有数据跑通流程，再增加硬件和训练成本。

| 目标 | 起点 | 下一步 | 跑通的标志 |
| --- | --- | --- | --- |
| 零硬件理解仿真 | [MuJoCo 入门](https://mujoco.readthedocs.io/en/stable/overview.html) + [Menagerie 模型](https://github.com/google-deepmind/mujoco_menagerie) | 加载模型，查看关节、执行器与传感器，再修改控制输入 | 能解释模型状态与控制输入的对应关系 |
| 机械臂采集与模仿学习 | [LeRobot 官方文档](https://huggingface.co/docs/lerobot)；图形操作可从 [LeLab](https://github.com/huggingface/leLab) 开始 | 选受支持硬件 → 校准 → 遥操作 → 记录 episode → 检查回放 → 训练策略 | 数据的动作、图像和时间轴对应正确，再开始训练 |
| 已有数据研究 VLA | [OpenPI](https://github.com/Physical-Intelligence/openpi#readme) | 先运行官方推理示例，再检查数据格式、动作空间和模型配置，按官方示例微调 | 自有样本能通过数据转换与推理；评估与训练数据分离 |
| ROS 2 机械臂应用 | [MoveIt 2 教程](https://moveit.picknik.ai/main/index.html) | 先在示例机器人中规划，再接入自己的 URDF、关节限制和控制器 | 仿真中完成碰撞检查、规划与执行 |

<a id="ros2-navigation"></a>

## 无硬件练习 ROS 2 移动导航

1. 按 [Gazebo 安装指南](https://gazebosim.org/docs/latest/ros_installation/) 选择匹配的 ROS 2 和 Gazebo 版本。以下路线采用 ROS 2 Jazzy 与 Gazebo Harmonic。
2. 按 [Nav2 Jazzy 入门](https://docs.nav2.org/jazzy/getting_started/index.html) 启动 TurtleBot 仿真与 RViz。按教程设置初始位姿，再选一个可达的导航目标。
3. 在 RViz 观察规划路径和代价地图，并确认机器人到达目标。若地图、里程计或传感器数据缺失，先核对仿真是否运行，以及 [ros_gz](https://github.com/gazebosim/ros_gz) 桥接配置是否包含所需话题。

<a id="ros2-record-replay"></a>

## 无硬件练习 ROS 2 录制与回放

准备好 ROS 2 Jazzy、`demo_nodes_cpp`、`demo_nodes_py` 和 [MCAP 存储插件](https://index.ros.org/p/rosbag2_storage_mcap/)。每个终端都加载同一套 Jazzy 环境，使用同一个测试用 ROS 域。示例只录制和回放 `/chatter` 文本话题。

1. 在第一个终端运行 `ros2 run demo_nodes_cpp talker`。在第二个终端录制几秒，然后按 Ctrl+C 结束录制，再停止 talker。

   ```bash
   ros2 bag record -s mcap -o chatter-demo /chatter
   ```

2. 运行 `ros2 bag info chatter-demo`，确认话题是 `/chatter`、消息类型是 `std_msgs/msg/String`、计数大于零。保留整个 `chatter-demo` 目录，其中包含 `metadata.yaml` 和录制文件。若另装了 [MCAP CLI](https://mcap.dev/guides/cli)，可将目录中实际的 `.mcap` 文件传给 `mcap info`，在没有 ROS 2 的机器上查看频道和消息数。
3. 先在一个终端运行 `ros2 run demo_nodes_py listener`，再在另一个终端运行 `ros2 bag play chatter-demo`。当原来的 talker 已停止，listener 仍能收到录下的消息，就跑通了回放。

参考 [Jazzy 录制与回放教程](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)和 [Jazzy MCAP 插件说明](https://github.com/ros2/rosbag2/blob/jazzy/rosbag2_storage_mcap/README.md)。有了包含点云或遥测数据的录包后，可在 [资源目录](../README.md#robots) 查找 LidarView 或 PlotJuggler。

<a id="ros2-tracing"></a>

## 无硬件练习 ROS 2 追踪与回调耗时分析

使用 Linux 和 ROS 2 Jazzy。每个终端都加载同一套 Jazzy 环境并使用同一个测试 ROS 域。按 [ros2_tracing 的 Jazzy 说明](https://github.com/ros2/ros2_tracing/tree/jazzy)检查 LTTng 和追踪工具是否可用，分析工具也选用对应发行版分支。

1. 在第一个终端运行 `ros2 trace`，按提示启动追踪。先启动追踪，再启动节点，以便记录节点和回调的初始化事件。
2. 在另外两个终端分别运行 `ros2 run demo_nodes_cpp listener` 和 `ros2 run demo_nodes_cpp talker`。确认 listener 收到消息，再按追踪终端的提示结束采集并记下输出目录。
3. 使用 [tracetools_analysis 的 Jazzy 文档](https://github.com/ros-tracing/tracetools_analysis/tree/jazzy)，将实际追踪目录传给 `ros2 trace-analysis process`。按上游 Python 示例查询订阅回调耗时。能看到多次回调记录就跑通了流程；这里的耗时描述回调执行，端到端消息延迟需要另外配对事件计算。
4. 需要比较两套配置时，保持负载和软件版本一致，并记录硬件与配置。可从 [RobotPerf 基准说明](https://github.com/robotperf/benchmarks/tree/main/benchmarks)选择接近实际任务的负载。

本路线依据上游文档编写，示例尚未在本仓库运行。

## 选择前确认

- **数据与硬件：** 确认关节顺序、单位、频率、相机标定和动作空间。训练与部署配置应保持一致。
- **计算资源：** 浏览数据、仿真、训练和部署的资源需求不同；按对应项目的安装说明选择环境。
- **许可：** 项目代码、模型权重与数据集分别查看许可证或模型卡。
- **真机操作：** 先完成标定、关节限位、低速验证和急停检查，再运行策略。

## 维护本清单

从仓库根目录运行，无需第三方依赖或联网：

```bash
python scripts/check_catalog.py
```

检查资源总数、四大方向计数、四列表格连续性、重复名称与内部导航。外部仓库的可访问性和内容更新依据每期列出的官方来源人工核查。

[返回资源导航](../README.md#navigation)
