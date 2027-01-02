# awesome-robotics 更新记录

## 2027-01-02

- 为 Nav2 增加[地图上下颠倒的排查练习](docs/learning-paths.md#nav2-grid-row-order)。在 Windows 上用 Python 3.12 和 3.14 逐格核对 [Jazzy 测试地图及预期数组](https://github.com/ros-navigation/navigation2/tree/7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/test)，倒转行序后错误从 26 格降至 0 格。未运行 ROS 2 或 Nav2。总数仍为 247 项。

- 收录 [python-can](https://github.com/hardbyte/python-can)，增加[关节日志中混入 CAN 扩展帧的排查练习](docs/learning-paths.md#can-standard-id-filter)。在 Windows 上用 Python 3.12、3.14 和 [python-can 4.7.0](https://pypi.org/project/python-can/4.7.0/) 的虚拟总线核对两种过滤器的接收结果。未连接硬件。共 247 项资源，嵌入式系统方向 18 项。

- 修复将同一项目名写成链接或行内代码时跨分类查重漏报的问题。检查结果会同时标出重复行和首次收录的行号，便于合并条目。资源总数仍为 246。

## 2027-01-01

- 修正将 DeepSeek-V3 称为最新版本的过时介绍，增加[离线部署前的分片核对练习](docs/learning-paths.md#deepseek-v3-shards)。在 Windows 上用 Python 3.12、3.14 读取[官方索引](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/e815299b0bcbac849fa540c768ef21845365c9eb/model.safetensors.index.json)，确认第 160 个分片同时包含主模型输出层和多词元预测模块的权重。未下载权重或运行模型。总数仍为 246，机器学习方向 39 项。

- 收录 [simple-pid](https://github.com/m-lundberg/simple-pid)，补充[目标轮速归零后驱动指令仍保持最大值的排查练习](docs/learning-paths.md#pid-wheel-speed-limits)。在 Windows 上用 Python 3.12、3.14 和 [simple-pid 2.0.1](https://pypi.org/project/simple-pid/2.0.1/) 回放合成轮速读数，核对比例项、积分项和限幅后的指令。未连接电机。共 246 项资源，机器人方向 185 项。

- 将已跳转到 Qwen3-VL 的旧入口换为 [Qwen2-VL 官方模型卡](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)，补充[相机图像尺寸对照练习](docs/learning-paths.md#qwen-vl-camera-grid)。在 Windows 上用 Python 3.12、3.14 运行练习及上游图像缩放函数，核对两组尺寸的合成图像。未加载模型或连接相机。总数仍为 245，机器学习方向 39 项。

- 收录 [py_trees](https://github.com/splintered-reality/py_trees)，增加[巡逻与拍照的行为树练习](docs/learning-paths.md#py-trees-selector)。在 Windows 上用 Python 3.12、3.14 和 [py_trees 2.6.1](https://pypi.org/project/py-trees/2.6.1/) 核对选择器的分支切换和检查次数。未运行 ROS 或连接机器人。共 245 项资源，机器人方向 184 项。

- 修复方向和专题导航表中链接文字为空白或仅含注释时仍能通过检查的问题。机器人专题检查也会逐格识别链接，避免将分处两格的文字误认成一个入口。资源总数仍为 244。

- 标明 [Caffe2 已归档](https://github.com/facebookarchive/caffe2)，补充[模型库](https://github.com/facebookarchive/models)和 [SqueezeNet 文件核对练习](docs/learning-paths.md#caffe2-lfs)。在 Windows 上用 Python 3.12 和 3.14 对照源码 ZIP 中的 Git LFS 指针，核对两份模型文件的字节数和 SHA-256 摘要。未安装 Caffe2 或执行推理。总数仍为 244，机器学习方向 39 项。

- 为 OpenCat 补上 [BiBoard 固件入口](https://github.com/PetoiCamp/OpenCatEsp32-Quadruped-Robot)，增加[主板选型和工程目录对照表](docs/learning-paths.md#opencat-board)。在 Windows 上用 Python 3.12 核对 NyBoard、BiBoard 两份源码 ZIP，确认只去掉目录名末尾的 `-main` 仍不符合 Arduino 的命名要求。未编译或烧录固件。总数仍为 244，机器人方向 183 项。

- 收录 [Trimesh](https://github.com/mikedh/trimesh)，新增 [URDF 网格缩放练习](docs/learning-paths.md#trimesh-urdf-scale)。在 Windows 上用 Python 3.12、3.14 和 [Trimesh 5.2.6](https://pypi.org/project/trimesh/5.2.6/) 读回合成 STL，核对补齐碰撞网格缩放前后的尺寸。未运行 ROS 或碰撞检测。共 244 项资源，机器人方向 183 项。

- 修复空白项目名、作者和介绍仍能通过目录检查的问题。检查脚本也会指出链接文字只有空白或注释的项目入口，保留原来的行号和计数。资源总数仍为 243。

- 将 Gameduino 2/3 的众筹入口换成 [Arduino 库安装指南](https://excamera.com/sphinx/gameduino2/code.html)和[作者源码](https://github.com/jamesbowman/gd2-lib)，补充[示例图片下载及读卡排查方法](docs/learning-paths.md#gameduino-jpeg)。在 Windows 上用 Python 3.12 和 3.14 核对库文件清单并解码作者提供的 128 × 128 JPEG，未编译或烧录 Arduino 程序。总数仍为 243，嵌入式系统 17 项。

- 更新 [Apollo](https://github.com/ApolloAuto/apollo) 的定位消息入口，补充[车头方向排查练习](docs/learning-paths.md#apollo-heading)。在 Windows 上用 Python 3.12 搭配 [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/)、Python 3.14 搭配 [SciPy 1.17.0](https://pypi.org/project/scipy/1.17.0/) 核对上游测试中的四组姿态，复现选错前向轴导致的 90° 偏差。未运行 Apollo 或连接实车。总数仍为 243，机器人方向 182 项。

- 将 3D8 光立方的入口改为[作者的 Arduino 源码](https://github.com/aguegu/dot-matrix)，更正尺寸为 8 × 8 × 8，补充[位序排查练习](docs/learning-paths.md#cube-3d8-bit-order)。在 Windows 上用 Python 3.12 和 3.14 核对 512 个坐标对应的字节与位，未烧录固件或连接光立方。总数仍为 243，嵌入式系统 17 项。

- 修复 HTML 注释中的链接和锚点也能通过目录检查的问题。检查脚本会指出被注释掉的项目入口和专题链接，忽略独立注释块里的草稿，保留原文行号。资源总数仍为 243。

- 为 [ACT](https://github.com/tonyzhaozh/act) 补充[夹爪指令写入与回读练习](docs/learning-paths.md#act-gripper-write)。在 Windows 上用 Python 3.12 搭配 [h5py 3.12.1](https://pypi.org/project/h5py/3.12.1/)、Python 3.14 搭配 [h5py 3.15.1](https://pypi.org/project/h5py/3.15.1/) 比较两种索引赋值的结果。只读写合成动作，未运行 ACT 仿真或训练。总数仍为 243，机器人方向 182 项。

- 为 [GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) 增加[检测框与空标签练习](docs/learning-paths.md#groundingdino-thresholds)。在 Windows 上用 Python 3.12 和 3.14 验证三组阈值，演示单独删掉空标签会让剩余短语与检测框错配。仅使用合成分数，未加载模型权重或运行相机推理。总数仍为 243，机器学习 39 项。

## 2026-12-31

- 收录 [scikit-learn](https://github.com/scikit-learn/scikit-learn)，新增[示范轨迹划分练习](docs/learning-paths.md#episode-split)。在 Windows 上用 Python 3.12、3.14 和 [scikit-learn 1.8.0](https://pypi.org/project/scikit-learn/1.8.0/) 对比 PushT 的逐帧和分组划分。仅使用示范编号和帧数，未下载视频或训练策略。总数 243，机器学习 39 项。

- 收录 [pySerial](https://github.com/pyserial/pyserial)，新增[轮式编码器串口回环练习](docs/learning-paths.md#serial-encoder-lines)。在 Windows 上用 Python 3.12、3.14 和 [pySerial 3.5](https://pypi.org/project/pyserial/3.5/) 测试每次读取 1 至 15 字节的情况，拼接半行后均能还原三次计数。仅使用合成数据，未连接控制板或编码器。总数 242，嵌入式系统 17 项。

- 收录 [pyproj](https://github.com/pyproj4/pyproj)，新增[卫星定位轨迹方向练习](docs/learning-paths.md#gnss-axis-order)。在 Windows 上用 Python 3.12、3.14 和 [pyproj 3.7.2](https://pypi.org/project/pyproj/3.7.2/) 对比三种传参方式，验证经纬度填反时轨迹方向会改变。仅使用合成坐标，未运行 ROS 或连接接收机。总数 241，机器人方向 182 项。

- 修复 Windows 下跨文档链接大小写错误仍能通过检查的问题。以 `/` 开头的仓库内 Markdown 链接也会检查目标文件和锚点。本次未增删资源。

- 在 SciPy 条目中补充 [Slerp](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.spatial.transform.Slerp.html) 和[偏航角插值练习](docs/learning-paths.md#yaw-interpolation)。在 Windows 上用 Python 3.14 和 [SciPy 1.17.0](https://pypi.org/project/scipy/1.17.0/) 验证跨越 ±180° 时直接平均读数会将测距点放到相反方向。仅使用合成数据，未连接雷达或实车。总数仍为 243，机器人方向 182 项。

- 补充 [LIO-SAM 的 ROS 2 分支](https://github.com/TixiaoShan/LIO-SAM/tree/ros2)和[点云字段核查方法](docs/learning-paths.md#lio-sam-fields)。对照两个分支的配置与源码，在 Windows 上用 Python 3.14 和 [Rosbags 0.11.11](https://pypi.org/project/rosbags/0.11.11/) 读取合成的 ROS 1 和 ROS 2 录包，检查逐点时间、线号和空话题。未运行 LIO-SAM 或连接雷达。仍为 243 项资源，其中机器人方向 182 项。

- 修复首页[资源导航](README.md#navigation)中隐藏的第四列能让错误计数通过检查的问题。现在按第三列核对资源数，并检查方向总数、重复或缺失的方向入口和表格中断。仍为 4 大方向、243 项资源。

- 更正 Tello 条目的厂商信息，分别给出 [Ryze SDK 文档](https://www.ryzerobotics.com/tello/downloads)与 [Python 2.7 示例](https://github.com/dji-sdk/Tello-Python)。在 Windows 上用 Python 3.12 和 3.14 验证[状态报文解码](docs/learning-paths.md#tello-state-bytes)，仅使用合成数据，未连接无人机。仍为 243 项资源，其中机器人方向 182 项。

- 补充[树莓派颜色追踪示例](https://github.com/automaticdai/rpi-object-detection)的相机选择和[红色标记练习](docs/learning-paths.md#pi-red-marker)。在 Windows 上用 Python 3.14 和 [OpenCV 4.13.0.92](https://pypi.org/project/opencv-python/4.13.0.92/) 验证单个色相区间会误选较大的绿色物体，分两段取色后可定位红色标记。仅使用合成画面，未连接树莓派或相机。仍为 243 项资源，其中机器人方向 182 项。

- 修复带标题、尖括号或配对圆括号的[行内链接](https://github.github.com/gfm/#links)漏检问题。目录检查现在会指出这类链接中缺失的文档与锚点，也能识别带标题的项目地址并核对重复仓库。仍为 243 项资源。

- 为 Rosbags 补充[离线读取 ROS 2 深度图的练习](docs/learning-paths.md#ros-image-step)。在 Windows 上用 Python 3.14、[Rosbags 0.11.11](https://pypi.org/project/rosbags/0.11.11/) 和 [NumPy 2.6.0](https://pypi.org/project/numpy/2.6.0/) 验证行尾填充和像素字节序对读数的影响，并将合成图像写入 MCAP 后读回核对。未运行 ROS 或连接相机。仍为 243 项资源，其中机器人方向 182 项。

- 补充[树莓派环境监测站](https://github.com/automaticdai/rpi-environmental-sensing)的颗粒物采集与 MQTT 发布说明。用 Python 3.12 和 3.14 离线核对[同一帧中的两组 PM2.5 读数](docs/learning-paths.md#pms7003-fields)，仅使用合成数据，未连接传感器或 MQTT 服务。仍为 243 项资源，其中嵌入式系统 17 项。

## 2026-12-30

- 修复“项目地址”留空时，介绍中的文章链接仍能让目录检查通过的问题。检查会指出缺少入口的行和列，仓库查重也会忽略行内代码示例。仍为 8 个机器人专题、240 项资源。

- 补齐 RoboPeak [投射键盘](https://github.com/robopeak/laserkbd)和 [3D 扫描仪](https://github.com/robopeak/rp-3d-scanner)的源码入口，保留作者文章和扫描仪旧版归档。新增[光斑偏移练习](docs/learning-paths.md#robopeak-pixel-shift)，用 Python 3.12、3.14 对照客户端公式复算三组合成坐标，未编译客户端或连接硬件。总数仍为 240，嵌入式系统 16 项。

- 补充 YOLOX 的 [ONNX Runtime 示例](https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/demo/ONNXRuntime/onnx_inference.py)与[检测框还原练习](docs/learning-paths.md#yolox-box-coordinates)。用 Python 3.12、3.14 对比宽屏和正方形输入，另在 Python 3.14 上用合成图像运行官方预处理函数和坐标还原片段，未加载模型或连接相机。总数仍为 240，机器学习 38 项。

- 收录 [Shapely](https://github.com/shapely/shapely)，新增[窄通道转向练习](docs/learning-paths.md#turning-footprint)。在 Windows 上用 Python 3.12、3.14 和 [Shapely 2.2.0](https://pypi.org/project/shapely/2.2.0/) 离线检查两种通道宽度下的车身轮廓，未运行 Nav2 或实车。总数 240，机器人方向 181 项。

- 修复机器人专题导航表多出一列时，GitHub 隐藏入口而目录检查仍通过的问题。检查会指出超出表格宽度的行和缺失的专题入口，也会报告表头与分隔行列数不一致。仍为 8 个专题、239 项资源，其中机器人方向 180 项。

- 更新 MuJoCo 的[版本入口](https://github.com/google-deepmind/mujoco/releases/tag/4.2.0)，补充[单关节臂练习](docs/learning-paths.md#mujoco-site-positions)。在 Windows 上用 Python 3.12、3.14 和 [mujoco-core 4.2.0](https://pypi.org/project/mujoco-core/4.2.0/) 验证了臂尖坐标更新和轨迹快照，未使用图形界面或真实机械臂。总数仍为 239，机器人方向 180 项。

- 收录 [cantools](https://github.com/cantools/cantools)，用[关节电流练习](docs/learning-paths.md#can-signed-current)排查 CAN 报文中负数被读成大正数的问题。总数 239，嵌入式系统 16 项。已在 Windows 上用 Python 3.12、3.14 和 [cantools 46.0.0](https://pypi.org/project/cantools/46.0.0/) 离线解码合成数据，未连接硬件。

- 目录检查现在会报告实践路线等文档中的重复显式锚点，列出文件、重复位置和首次定义的行号。不同文档可以复用同名锚点。总数仍为 238，机器人方向 180 项。

- 收录 [RobotPy WPIMath](https://github.com/robotpy/mostrobotpy)，用[差速小车限速练习](docs/learning-paths.md#differential-wheel-limits)比较逐轮截断和按比例缩放对转弯半径的影响。总数 238，机器人方向 180 项。已在 Windows 上用 Python 3.12、3.14 和 [robotpy-wpimath 2026.2.2](https://pypi.org/project/robotpy-wpimath/2026.2.2/) 验证示例中的两档限速，未连接实车。

- 区分小觅 Standard 与 Depth 相机的 SDK，补充 [D SDK](https://github.com/slightech/MYNT-EYE-D-SDK) 和[右图缺失排查表](docs/learning-paths.md#mynt-eye-stereo)。总数 237，机器人方向 179 项。已用 Python 解析两个 ROS 1 包的配置，核对官方源码中的默认参数和四种图像流模式，未编译 SDK、运行 ROS 或连接相机。

- 修复资源表丢失分隔行或表头少一列时目录检查仍通过的问题。检查会标出表头行号，列数错误的分隔行也不会被误计为新资源。总数仍为 236，机器人方向 178 项。

- 收录 [OpenCV ArUco](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html)，新增[标记尺寸与深度估计练习](docs/learning-paths.md#aruco-marker-scale)。总数 236，机器人方向 178。已在 Windows、Python 3.14.3、[opencv-python 4.13.0.92](https://pypi.org/project/opencv-python/4.13.0.92/) 和 [NumPy 2.3.5](https://pypi.org/project/numpy/2.3.5/) 下用合成图像验证两种边长设定，未连接相机或机械臂。

## 2026-12-29

- 补充 [VINS-Fusion 仅双目定位](docs/learning-paths.md#vins-euroc-inputs)和 VINS-Mono 的 EuRoC 启动入口。已核对上游订阅条件，在 Windows、Python 3.14.3 和 [opencv-python 4.13.0.92](https://pypi.org/project/opencv-python/4.13.0.92/) 下读取三份配置，用四组模拟话题名验证选择结果。未运行 ROS 或回放数据集。总数仍为 235，机器人方向 177 项。

- 将 Cobot Magic 的入口从厂商主页改为[官方索引](https://github.com/agilexrobotics/agilexrobotics#readme)列出的[模型仓库](https://github.com/agilexrobotics/mobile_aloha_sim)，补充 RViz 启动文件和[相机关节链练习](docs/learning-paths.md#cobot-camera-links)。已用 Python 解析上游 URDF，核对三台相机到机身的关节路径。未运行 ROS 或连接真机。总数仍为 235，机器人方向 177 项。

- 修正宇树 Go1、Go2 的 ROS 入口，区分 [ROS 1 模型与仿真](https://github.com/unitreerobotics/unitree_ros)、[Go1 真机通信](https://github.com/unitreerobotics/unitree_ros_to_real)和 [Go2、B2 的 ROS 2 状态订阅](https://github.com/unitreerobotics/unitree_ros2)，补充 [unitree_guide](https://github.com/unitreerobotics/unitree_guide) 的仿真依赖。已核对官方说明和订阅示例源码，未编译或运行仿真，未连接真机。总数仍为 235，机器人方向 177 项。

- 收录 [Modern Robotics](https://github.com/NxRLab/ModernRobotics)，新增[两连杆机械臂奇异位形练习](docs/learning-paths.md#arm-tip-singularity)。总数 235，机器人方向 177。已在 Windows、Python 3.12.10、[modern-robotics 1.1.1](https://pypi.org/project/modern-robotics/1.1.1/) 和 [NumPy 2.0.2](https://pypi.org/project/numpy/2.0.2/) 下核对三个肘角的矩阵秩、关节角速度和末端速度误差。仅用理想平面模型计算，未连接硬件。

- 目录检查现在会核对首页的机器人专题数，报告专题导航表中漏掉的入口、重复链接和指向其他分类的链接。现有 8 个机器人专题、234 个资源条目保持不变。

- 根据[官方迁移说明](https://github.com/OpenAtomFoundation/TobudOS)更新 TencentOS Tiny 开源项目的目录入口，保留旧名以便检索，并分别链接 [TobudOS](https://atomgit.com/tobudos) 的内核、开发文档、硬件适配和物联网组件。已核对四个仓库的页面和 Git 默认分支，未编译或上板。总数仍为 234，架构与操作系统 5 项。

- 将原来标为开发板的 [ESP-IDF](https://github.com/espressif/esp-idf) 更正为固件开发框架，另收录 [ESP32-DevKitC V4 开发板手册](https://docs.espressif.com/projects/esp-dev-kits/zh_CN/latest/esp32/esp32-devkitc/user_guide.html)。总数 234，嵌入式系统 15。在 Windows、Python 3.12.10 下使用 [ESP-IDF v6.1.1](https://github.com/espressif/esp-idf/releases/tag/v6.1.1) 的工具实跑[分区表练习](docs/learning-paths.md#esp32-partitions)，验证了自动对齐和分区重叠报错，未编译固件或连接开发板。

- 收录 [NetworkX](https://github.com/networkx/networkx)，新增[移动机器人栅格选路练习](docs/learning-paths.md#grid-path-cost)。总数 233，机器人方向 176。在 Windows、Python 3.12.10 和 [NetworkX 3.7](https://pypi.org/project/networkx/3.7/) 下调整过门时间，验证了绕行更快、直行更快和两者耗时相同三种情况。仅使用合成栅格，未运行 ROS 或连接硬件。

- 修复目录检查漏掉未加粗项目名的问题。资源表中的普通文本条目也会计入总数和分类数量，并检查重复项目、列数和来源链接。资源总数保持 232，机器人方向 175。

- 收录 [Xacro](https://github.com/ros/xacro)，新增[双相机支架间距练习](docs/learning-paths.md#xacro-mounts)。总数 232，机器人方向 175。在 Windows、Python 3.12.10 和 [Xacro 2.2.0](https://pypi.org/project/xacro/2.2.0/) 下生成两份 URDF，核对了 20 厘米和 30 厘米间距下的父子连杆和关节位置。未运行仿真或连接硬件。

- 收录 [SciPy RigidTransform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.RigidTransform.html)，新增[用已知点检查四元数顺序的练习](docs/learning-paths.md#sensor-transform)。总数 231，机器人方向 174。在 Windows、Python 3.14.3 和 [SciPy 1.17.0](https://pypi.org/project/scipy/1.17.0/) 下验证了默认顺序、分量错位和指定 `scalar_first=True` 三种情况。仅使用合成坐标，未接入 ROS 或实机。

- 修复离线导航检查对代码示例的误判。单行行内代码和围栏代码块中的示例链接、锚点不再参与导航检查，实际失效的链接仍按原文件行号报告。资源总数保持 230。

## 2026-12-28

- 收录 [Rosbags](https://ternaris.gitlab.io/rosbags/)，为 ROS 2 录制与回放路线补充[用 Python 离线读取消息的示例](docs/learning-paths.md#rosbags-offline)。总数 230，机器人方向 173。在 Windows、Python 3.14.3 和 [Rosbags 0.11.11](https://pypi.org/project/rosbags/0.11.11/) 下用合成 MCAP 验证了多话题筛选、首条文本和计数，以及话题缺失、类型不符和空话题的情况。未运行 ROS 2 节点或使用实机录包。

- 新增 [evo 轨迹评估练习](docs/learning-paths.md#evo-trajectory)，用三帧合成数据比较固定偏移和单步位移误差。在 Windows、Python 3.14.3 和 [evo 1.38.3](https://pypi.org/project/evo/1.38.3/) 下运行了示例，核对了对齐前后的 APE 和两组 RPE。未使用实测轨迹，资源总数仍为 229。

## 2026-12-26

- 在[人形与足式机器人](README.md#legged)中收录 [itwalks](https://github.com/abdumutalipabay0/itwalks)，用于小型足式机器人的步态搜索与仿真评估。由项目作者通过 [PR #71](https://github.com/ShuaixinHuang/awesome-robotics/pull/71) 推荐。总数 229，机器人方向 172。2026-12-27 核查了上游 [v0.3.1](https://github.com/abdumutalipabay0/itwalks/releases/tag/v0.3.1) 的源码、[测试记录](https://github.com/abdumutalipabay0/itwalks/blob/v0.3.1/validation/README.md)和 [MIT 许可证](https://github.com/abdumutalipabay0/itwalks/blob/v0.3.1/LICENSE)，未复跑仿真或进行实机测试。

## 2026-12-18

- 在 [SLAM、感知与状态估计](README.md#slam) 中新增 [Kalibr](https://github.com/ethz-asl/kalibr)、[KISS-ICP](https://github.com/PRBonn/kiss-icp) 和 [evo](https://github.com/MichaelGrupp/evo)，按输入数据补充选型指南。总数 228，机器人方向 171。仅核查上游文档，未运行示例或测试真机。

## 2026-12-17

- 根据 [LeRobot v0.7.1 官方发布说明](https://github.com/huggingface/lerobot/releases/tag/v0.7.1)，为现有条目补充 Trackio 默认同步行为及本地保留选项。总数 225，机器人方向 168。仅核查发布说明，未运行训练或验证同步。

## 2026-12-14

- 收录 [SO101-hybrid-manipulation](https://github.com/enesbirlik/so101-hybrid-manipulation)，补充 SO-101 的 ROS 2 集成与方块操作示例。总数 225，机器人方向 168。核查了[作者公告](https://discourse.openrobotics.org/t/60940)、仓库文档和 Apache-2.0 许可证，未运行示例或测试真机。

- 收录 [RoboFACTS](https://github.com/Lorite/robofacts)，补充机器人实验试次规划与验证工具。总数 224，机器人方向 167。核查了[作者公告](https://discourse.openrobotics.org/t/60936)、项目文档和 Apache-2.0 许可证，未运行实验或后端。

- 收录 [bagwatch](https://github.com/subhapradeep/bagwatch) 和 [ufca_ik_moveit](https://github.com/wanweiwei07/ufca_ik_moveit)，补充 ROS 2 MCAP 离线审计和 MoveIt 2 逆运动学资源。总数 223，机器人方向 166。核查了双方仓库文档、MIT 许可证及作者公告（[bagwatch](https://discourse.openrobotics.org/t/60924)、[ufca_ik_moveit](https://discourse.openrobotics.org/t/60927)），未运行工具、插件或复测性能。

## 2026-12-13

- 收录 [botsim](https://github.com/radevgit/botsim)，补充仓储移动机器人车队调度与交通仿真资源。总数 221，机器人方向 164。核查了[作者公告](https://discourse.openrobotics.org/t/60896)、仓库文档、MIT 许可证和 [v0.2.0 发布页](https://github.com/radevgit/botsim/releases/tag/v0.2.0)，未运行仿真或验证协议互操作性。

- 为已有 Nav2 条目补充 Lyrical 1.5.4 的 API 迁移说明。核查了[正式发布](https://github.com/ros-navigation/navigation2/releases/tag/1.5.4)和[维护者公告](https://discourse.openrobotics.org/t/60876)，未运行导航或验证二进制安装。总数 220，机器人方向 163。

## 2026-12-12

- 收录 [ROBOTIS Hand](https://github.com/ROBOTIS-GIT/robotis_hand)，补充灵巧手的 ROS 2 软件包和 MuJoCo 模型。总数 220，机器人方向 163。核查了官方文档、许可证和 [1.1.0 发布说明](https://github.com/ROBOTIS-GIT/robotis_hand/releases/tag/1.1.0)，未运行 ROS 2、仿真或真机。

## 2026-12-11

- 收录 [StrataSLAM](https://github.com/EasyNavigation/StrataSLAM)，补充 ROS 2 多楼层建图资源。总数 219，机器人方向 162。核查了上游文档、许可证和 [v0.6.0 发布说明](https://github.com/EasyNavigation/StrataSLAM/releases/tag/v0.6.0)，未运行 ROS 2 或仿真建图。

- 收录 [plugged-in](https://github.com/Yadunund/plugged-in)，补充 UR5e 视觉引导插接的仿真参考。总数 218，机器人方向 161。核查了上游文档和许可证，未运行仿真或复测成绩。

- 收录 [tf2_shm](https://github.com/Maik13579/tf2_shm)，用于在同一 Linux 主机上共享 ROS 2 坐标变换历史。总数 217，机器人方向 160。核查了[作者公告](https://discourse.openrobotics.org/t/60848)、仓库文档和许可证，未运行节点或复测基准。

- 根据 [社区投稿 #57](https://github.com/ShuaixinHuang/awesome-robotics/issues/57) 收录 [具身中国](https://embodiedcn.com/) 人形机器人目录及其法语、西语入口。总数 216，机器人方向 159。核查了三站主页，并抽查 Unitree G1 型号页的厂商来源链接。

## 2026-12-10

- 收录 [OpenCVDataflowGUI](https://github.com/votecoffee/OpenCVDataflowGUI)，补充带可选 ROS 2 Lyrical 集成的可视化感知工具。总数 215，机器人方向 158。核查了[作者公告](https://discourse.openrobotics.org/t/60801)、仓库文档和主项目许可证，未运行界面或 ROS 2 集成。

- 收录 [RobotPerf](https://github.com/robotperf/benchmarks)，在 ROS 2 跟踪实践中补充基准选型与结果记录说明。总数 214，机器人方向 157。核查了上游基准目录和许可证。

- 收录 [ros2_tracing](https://github.com/ros2/ros2_tracing) 和 [tracetools_analysis](https://github.com/ros-tracing/tracetools_analysis)，补充 [Jazzy 回调跟踪实践](docs/learning-paths.md#ros2-callback-tracing)与英文导航。总数 213，机器人方向 156。核查了 Jazzy 官方教程与上游文档，未运行 ROS 2 示例。

- 收录 [Arm Planning Is Not Magic](https://autonomics-labs.github.io/arm-planning-is-not-magic/v2/) 交互式机械臂运动规划课程。总数 211，机器人方向 154。核查了[作者公告](https://discourse.openrobotics.org/t/60783)、课程主页和仓库许可证，未运行笔记本或仿真实验。

## 2026-12-09

- 收录 [g1-walk-sim2sim](https://github.com/mohamedeyaad/g1-walk-sim2sim)，补充 Unitree G1 步态策略的控制延迟仿真实验。总数 210，机器人方向 153。核查了[作者公告](https://discourse.openrobotics.org/t/60745)、仓库文档和许可证，未运行仿真。

## 2026-12-08

- 收录 [Physical AI Rover](https://github.com/eldolor/physical-ai-rover)，补充基于 ROS 2 Humble 的室内物品搜寻原型。总数 209，机器人方向 152。核查了[作者公告](https://discourse.openrobotics.org/t/60742)、仓库文档及主项目许可证，未运行仿真或真机。

- 收录 [ros2_openvino_toolkit](https://github.com/intel/ros2_openvino_toolkit)，补充可配置的 ROS 2 感知推理工具。总数 208，机器人方向 151。核查了[维护者公告](https://discourse.openrobotics.org/t/60730)、上游发布和许可证，未构建或运行推理流程。

- 收录 [nav2_dynamic_footprint](https://github.com/DavidG-Develop/nav2_dynamic_footprint)，用于随关节运动更新 Nav2 代价地图中的机器人轮廓。总数 207，机器人方向 150。核查了[作者公告](https://discourse.openrobotics.org/t/59805)、仓库文档和许可证，未构建或运行节点。

- 收录 [ros2gen](https://github.com/ydkishore30/ros2gen)，用于同步 ROS 2 软件包构建文件。总数 206，机器人方向 149。核查了[作者公告](https://discourse.openrobotics.org/t/60707)、仓库文档和许可证，未运行工具或构建 ROS 2 软件包。

## 2026-12-07

- 补充 [RobotCAD v12.11.1](https://github.com/drfenixion/freecad.robotcad/releases/tag/v12.11.1) 对 FreeCAD 26.3 及以上版本的 MCP 工具调用崩溃修复。总数 205，机器人方向 148。已核查上游发布说明，未运行 FreeCAD 或 MCP 工具。

- 收录 [shmem_buffer_backend](https://index.ros.org/p/shmem_buffer_backend/)，补充 ROS 2 Lyrical 的共享内存后端及包名变更。总数 205，机器人方向 148。核查了 ROS Index、[作者发布说明](https://discourse.openrobotics.org/t/58414/5)和仓库许可证，未安装或运行。

- 收录 [rosbag2](https://github.com/ros2/rosbag2) 和 [MCAP CLI](https://mcap.dev/guides/cli)，新增 [ROS 2 Jazzy 录制、离线检查与回放实践](docs/learning-paths.md#ros2-record-replay)，并补上英文导航。总数 204，机器人方向 147。核查了 Jazzy 与 MCAP 官方文档，未运行 ROS 2 示例。

## 2026-12-06

- 收录 [Kinetifact](https://github.com/f-drakeland/kinetifact)，补充保留关节行为的 URDF 到 GLB 转换工具。总数 202，机器人方向 145。核查了[作者公告](https://discourse.openrobotics.org/t/60639)、v0.1.0 发布页和许可证，未运行转换或演示。

- 收录 [ManyForge](https://github.com/pastoriomarco/manyforge)，补充机械臂可视化编程和仿真工具。总数 201，机器人方向 144。核查了[作者公告](https://discourse.openrobotics.org/t/59559)、v0.4.2 发布页和仓库许可证，未运行容器、仿真或真机。

## 2026-12-05

- 收录 [RobotCAD](https://github.com/drfenixion/freecad.robotcad)，补充 FreeCAD 机器人设计与 ROS 2 导出工具。总数 200，机器人方向 143。核查了[作者公告](https://discourse.openrobotics.org/t/60618)、发布页和仓库许可证，未安装或运行工作台。

- 收录 [RViz Scene Lighting](https://github.com/Raptor-zip/rviz-scene-lighting)。总数 199，机器人方向 142。核查了上游文档和 MIT 许可证，未构建或运行插件。

## 2026-12-04

- 收录 [CIO-LIO](https://github.com/Cionix90/cio_lio)，补充可逐帧输出位姿协方差的 ROS 2 激光雷达惯性里程计。总数 198，机器人方向 141。核查了上游 README 和许可证，未运行里程计或复测基准。

- 收录 [OpenRUA](https://github.com/terminalworld/OpenRUA)，补充编码智能体使用原生 ROS 2 接口操作机器人的研究资料。总数 197，机器人方向 140。核查了[作者公告](https://discourse.openrobotics.org/t/60592)和仓库许可证，未运行演示、仿真或真机。

- 收录 [Primvaria](https://github.com/drscaon/primvaria)，补充机器人操作仿真的 OpenUSD 资产生成器。总数 196，机器人方向 139。核查了[作者公告](https://discourse.openrobotics.org/t/60596)及仓库许可证，未运行生成器或仿真。

- 收录 [NavRl](https://github.com/ahmedsleem109/NavRl)，补充基于 Nav2 的多机器人通行协调研究。总数 195，机器人方向 138。核查了[作者公告](https://discourse.openrobotics.org/t/60583)和仓库许可证，未运行演示或复现仿真。

- 收录 [Mini Pupper v4 RL](https://github.com/mangdangroboticsclub/mini_pupper_4_rl)，链接步态训练代码、仿真模型与教程。总数 194，机器人方向 137。核查了[作者公告](https://discourse.openrobotics.org/t/60564)和仓库许可证，未运行训练、仿真或真机。

## 2026-12-03

- 根据 [Gazebo 团队公告](https://discourse.openrobotics.org/t/60556)更新 Gazebo Sim 条目，标注 Ionic 停止维护与 Jetty LTS 迁移建议。资源总数为 193。已核查公告，未安装或测试迁移。

- 收录 [Robot Monitor](https://github.com/PhysicalFleet/robot_monitor)，补充 ROS 2 节点、话题与进程健康监控工具。总数 193，机器人方向 136。核查了[作者公告](https://discourse.openrobotics.org/t/60542)和仓库许可证，未运行上游软件。

- 收录 [ros2_shm_sensor_transport](https://github.com/Maik13579/ros2_shm_sensor_transport)，补充同机 ROS 2 图像和点云传输工具。总数 192，机器人方向 135。核查了[作者公告](https://discourse.openrobotics.org/t/60535)和仓库许可证，未运行上游软件或复测性能。

## 2026-12-02

- 根据 [MuJoCo 4.1.0 官方发布说明](https://github.com/google-deepmind/mujoco/releases/tag/4.1.0) 更新仿真器条目，补充 CPU 仿真步进优化和肌腱绕行建模。资源总数仍为 191。已核查发布说明，未运行仿真或复测性能。

- 收录 [Step-Scope](https://github.com/mohamedeyaad/Step-Scope) 可穿戴传感器原型。总数 191，嵌入式方向 14。核查了[作者公告](https://discourse.openrobotics.org/t/60503)、仓库文档和 MIT 许可证，未搭建硬件或运行软件。

- 收录 [Awesome Embodied AI](https://github.com/fendouai/awesome-embodied-ai)，补充英中双语机器人与具身智能资源导航。总数 190，机器人方向 134。核查了项目 README 和收录/排序说明；这是资料目录审阅，不代表安装或复现其中的上游项目。

## 2026-12-01

- 收录 [Unified Teleop XR](https://github.com/LiBinZyu/unified-teleop-xr)，补充 XR 追踪数据接入 ROS 2 的工具。总数 189，机器人方向 133。核查了[作者公告](https://discourse.openrobotics.org/t/60470)、发布页和 MIT 许可证，未安装或运行。

- 更新 ros2_pulse 条目，补充 0.9 系列按 DDS 域区分话题频率的能力。核查了[作者公告](https://discourse.openrobotics.org/t/60453)和 [v0.9.3 发布说明](https://github.com/TanayK07/ros2_pulse/releases/tag/v0.9.3)，未安装或运行上游工具。资源总数为 188。

## 2026-11-30

- 收录 [ROS F.A.I.R.y](https://github.com/mlisi1/ros_fairy) 和 [teleop2servo](https://github.com/AGH-CEAI/teleop2servo)，分别补充外场任务录包归档和 MoveIt 2 Servo 遥操作入口。总数 188，机器人方向 132。核查了作者公告、仓库文档和 Apache-2.0 许可证，未运行上游软件。

- 收录 [VizMini2](https://github.com/VizMini2/VizMini2)，补充 ROS 2 跨平台 3D 可视化入口。总数 186，机器人方向 130。核查了[作者公告](https://discourse.openrobotics.org/t/60414)、v1.1.0 发布页和 Apache-2.0 许可证，未安装或运行。

- 收录 [Cubic Doggo CD-14A Googboi](https://github.com/SphericalCowww/CubicDoggo_14A)，补充四足底盘与 SO-101 机械臂的 ROS 2 Jazzy 搭建案例。总数 185，机器人方向 129。核查了[作者公告](https://discourse.openrobotics.org/t/60412)和仓库许可证，未搭建或运行。

- 收录 [batchplan-ros](https://github.com/natsuku-lab/batchplan-ros)，补充 ROS 2 批量运动规划与 MoveIt 插件入口。总数 184，机器人方向 128。核查了[作者公告](https://discourse.openrobotics.org/t/60411)、仓库文档和 Apache-2.0 许可证，未运行演示。

## 2026-11-29

- 收录 [Rovant](https://github.com/octaboomai/Rovant)，补充 ROS 2 Humble 桌面开发工具。总数 183，机器人方向 127。核查了[作者公告](https://discourse.openrobotics.org/t/60400)、v0.2.5 发布页、官方文档和 Apache-2.0 许可证，未安装或运行。

- 收录 [SensorScope](https://github.com/ilovevampire/sensorscope)，补充 ROS 2 Jazzy 传感器实时查看和离线分析工具。总数 182，机器人方向 126。核查了[作者公告](https://discourse.openrobotics.org/t/60401)、仓库文档和 Apache-2.0 许可证，未运行上游软件。

- 收录 [ros2-snapshot](https://github.com/fitzyracing1/ros2-snapshot)，补充 ROS 2 图快照和离线差异比较工具。总数 181，机器人方向 125。核查了[作者公告](https://discourse.openrobotics.org/t/60403)、仓库文档与 MIT 许可证，未运行上游工具。

## 2026-11-27

- 收录 [DWARL](https://github.com/nobleo/dwarl)，补充差速移动机器人在 Nav2 中使用强化学习局部控制器的实验入口。总数 180，机器人方向 124。核查了[作者公告](https://discourse.openrobotics.org/t/60319)、官方文档和许可证，未运行仿真或真机测试。

- 收录 [ros-mobile-bridge](https://github.com/AuriLabsTech/ros-mobile-bridge) 开源协议适配库。总数 179，机器人方向 123。核查了作者公告和许可证，未运行样例。

## 2026-11-25

- 收录 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler)，补充机器人时序数据与遥测调试入口。总数 178，机器人方向 122。核查了 4.2.0 发布说明和仓库许可证，未运行应用。

## 2026-11-24

- 收录 [robot_stream](https://github.com/robot-stream/robot_stream)，补充 ROS 2 机器人视频与遥测入口。总数 177，机器人方向 121。核查了作者公告、仓库与许可，未运行参考应用或连接真机。

- 收录 [pnc-diag-mcp](https://github.com/VictorLiu0725/pnc-diag-mcp)，提供离线 ROS bag 与 MCAP 时序检查入口。总数 176，机器人方向 120。核查了作者公告与源码入口，未运行工具。

## 2026-11-23

- 收录 [BTick](https://sheriffathey.github.io/btick_docs/)，提供 ROS 2 行为树监控和 BehaviorTree.CPP v4 XML 编辑入口。总数 175，机器人方向 119。已核查作者公告、文档与许可证，未运行应用。

- 收录 [rqt_execution_flow](https://github.com/nivednivu1997/rqt_execution_flow)，提供 ROS 2 Jazzy 动作与服务调用的可视化调试入口。总数 174，机器人方向 118。核查了作者公告和许可证，未安装插件或运行示例。

- 收录 [OpenDroneLab v0.1.0](https://github.com/palcode/opendronelab/releases/tag/v0.1.0)，补充 PX4 软件在环仿真、状态估计评估和 MCAP 回放入口。该次收录后总数为 173，机器人方向为 117。核查了作者公告和发布页，未运行仿真或回放。

## 2026-11-22

- 合并社区投稿 [Elastra（PR #10）](https://github.com/ShuaixinHuang/awesome-robotics/pull/10)，补充 MuJoCo 弹性表面仿真实验入口。总数 172，机器人方向 116。已核查源码入口与论文，未运行仿真。

- 根据 [11 月 20 日作者公告](https://discourse.openrobotics.org/t/mobile-ros-an-open-source-ros-2-app-for-your-phone/60045) 和上游仓库收录 Mobile ROS，资源增至 171，机器人方向 115。本轮核查了公开说明与许可证，未安装应用或运行仿真。

- 根据 [Kitware 发布说明](https://www.kitware.com/lidarview-5-3-now-connected-to-ros2/) 收录 LidarView，资源增至 170，机器人方向 114。核查了文档，未运行 ROS 2 数据流或 MCAP 回放。
- 复查 X-Bot 原仓库返回 404，标注历史入口的访问状态。

- 为清单检查增加跨文档链接与锚点校验，并识别资源说明栏中的官方来源链接。

- 新增 Gazebo Sim 与 ros_gz，资源总数 169，机器人方向 113。补齐 Nav2 Jazzy 入门链接和中英文移动导航入口。
- 根据上游 README 标注初代 Qwen 的维护状态，保留历史入口。
- 核查范围覆盖上述官方仓库、文档和许可元数据。未运行 Nav2 仿真。

- 收录社区投稿 [R4R（PR #3）](https://github.com/ShuaixinHuang/awesome-robotics/pull/3)，记录有限仿真频率下的控制参数修正与实验入口。
- 收录社区投稿 [Robot Skill Hub（PR #2）](https://github.com/ShuaixinHuang/awesome-robotics/pull/2)，作为机器人源码与环境准备配方索引。
- 将资源导航和实践入口移到精选之前，在首页链接历次维护提交、社区贡献和清单检查。
- 增加英文快速指南，以及资源推荐和条目纠错模板。本次更新覆盖文档与贡献流程。

## 2026-11-14

- 根据官方仓库新增 LeLab，资源总数 165，机器人方向 109；LeRobot 与 OpenPI 已有条目，更新实践入口，不重复收录。
- 根据 MuJoCo 官方 Release 更新至 4.0.1（11 月 11 日发布），保留旧版本精选作为历史记录。
- 新增仿真、采集、VLA 与 ROS 2 实践路线、贡献说明和离线清单检查。
- 为八个机器人分类添加稳定导航锚点，修复 robot-data-diff / ros2_pulse 与表头之间的空行。
- 核查范围为本期官方 README、许可证元数据和发布说明；未运行模型训练或真机部署。

## 2026-10-23

- 新增 robot-data-diff 与 ros2_pulse，总数 164，机器人方向 108。
- 本周精选更新为 10 月 19—23 日，保留历史记录。
- 更新 MuJoCo 3.17.0 与 PlanSys2 4.0.0；官方 Release 和作者公告链接见 README 本期精选。
- 仅核查本期公开说明，未安装复现或全量复核历史外链。


## 2026-10-15

- 将本周精选更新为 2026-10-12—10-15，保留 10 月 5—8 日与 9 月 21—27 日历史精选。
- 新增 PlanSys2、Kairos、DendROS，资源总数由 159 调整为 162，机器人方向由 103 调整为 106。
- 根据 [MuJoCo 3.16.0 官方 Release](https://github.com/google-deepmind/mujoco/releases/tag/3.16.0) 更新仿真器条目，注明 10 月 14 日发布及 API 变更。
- 根据 [PlanSys2 作者公告](https://discourse.openrobotics.org/t/plansys2-moves-to-kairos-and-stn/58838)、[PlanSys2 仓库](https://github.com/PlanSys2/ros2_planning_system) 和 [Kairos 仓库](https://github.com/PlanSys2/kairos) 收录任务规划资源；明确迁移先进入 Rolling，不声称各发行版均已发布。
- 根据 [DendROS 作者公告](https://discourse.openrobotics.org/t/dendros-colored-ros2-terminal-output-with-utils/58797) 和 [官方仓库](https://github.com/mlisi1/DendROS) 收录日志工具，注明 Bash 集成及 Jazzy 开发测试环境。
- 核查日期为 2026-10-15，仅核查上述资源的公开说明与许可；未安装运行，未全量复核历史外链。新增收录日期不等于首次开源日期。

## 2026-09-11

### 名称与结构

- 将项目标题统一为 `awesome-robotics`；本地目录原本已使用此名称。
- 增加总目录、按目标快速开始、贡献指南和来源说明，统一表格空白格式。
- 保留原有资源及原作者来源，将原始项目链接移至致谢，移除误导性的当前维护者与旧站点声明。
- 当前目录没有 `.git` 或远程配置，本轮只修改本地文件，未改名或发布任何 GitHub 仓库。

### 新增资源及官方来源

| 项目 | 核查来源 | 收录内容 |
| --- | --- | --- |
| InternVLA-A 系列 | [官方仓库](https://github.com/InternRobotics/InternVLA-A-series) | A1.5 主分支、A1 历史分支及非商业许可说明；不将所有计划发布项视为已发布。 |
| InternNav | [官方仓库](https://github.com/InternRobotics/InternNav) | 具身导航训练、评测与模型入口。 |
| MPlib | [官方仓库](https://github.com/haosulab/MPlib) | 机械臂运动规划库。 |
| PiPER ROS | [官方仓库](https://github.com/agilexrobotics/piper_ros) | 机械臂 ROS 工作空间。 |
| GCOPTER | [官方仓库](https://github.com/ZJU-FAST-Lab/GCOPTER) | 多旋翼轨迹优化。 |
| Point-LIO | [官方仓库](https://github.com/hku-mars/Point-LIO) | 高带宽激光惯性里程计。 |

### 修正与核查来源

| 条目 | 修正 | 官方来源 |
| --- | --- | --- |
| XR-1 | 删除缺乏支撑的“国标级”描述，改为模型方法介绍。 | [仓库](https://github.com/Open-X-Humanoid/XR-1) |
| EngineAI | 修正厂商混淆，介绍实际控制与部署用途。 | [仓库](https://github.com/engineai-robotics/engineai_humanoid) |
| Fourier N1 | 将组织首页替换为具体文档仓库，明确其不是 SDK 源码仓库。 | [仓库](https://github.com/FFTAI/fourier-grx-N1) |
| Booster Gym | 使用具体训练仓库，删除未经本轮确认的型号与比赛 Demo 描述。 | [仓库](https://github.com/BoosterRobotics/booster_gym) |
| OpenLoong | 使用具体动力学控制仓库，说明该入口覆盖的内容。 | [仓库](https://github.com/loongOpen/OpenLoong-Dyn-Control) |
| Genesis | 更新重定向后的仓库地址，删除脱离测试条件的速度倍数。 | [仓库](https://github.com/Genesis-Embodied-AI/genesis-world) |
| MaixPy / Sipeed | 区分 MaixCAM 的 Python 工具与 K210 的 MaixPy-v1，修正 Sipeed 中文名称。 | [仓库](https://github.com/sipeed/MaixPy) |
| MXNet | 更新仓库地址，标记 2023-11-17 归档状态。 | [仓库](https://github.com/apache/mxnet) |
| Kimi K2 | 删除没有来源支持的 GPT-5.5 对标，改为模型用途。 | [仓库](https://github.com/MoonshotAI/Kimi-K2) |
| MiniMax-M2 | 删除易过期的排名描述，改为编码与智能体用途。 | [仓库](https://github.com/MiniMax-AI/MiniMax-M2) |

### 核查范围

以上来源于本轮联网查看的官方仓库 README、仓库状态和重定向结果。核查日期为 2026-09-11，不代表项目发布日期，也不代表已运行其代码或复现其性能。

本轮未逐一验证所有历史外链、硬件资料和模型授权。其余条目保留历史内容，后续应继续核查，尤其是历史 HTTP 网站、机构首页、版本参数与论文获奖信息。
