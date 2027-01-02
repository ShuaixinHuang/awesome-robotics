# 机器人实践路线

按目标选择最短路径。先用示例或已有数据跑通流程，再增加硬件和训练成本。

| 目标 | 起点 | 下一步 | 跑通的标志 |
| --- | --- | --- | --- |
| 零硬件理解仿真 | [MuJoCo 入门](https://mujoco.readthedocs.io/en/stable/overview.html) · [单关节臂练习](#mujoco-site-positions) | 核对臂尖位置，再加载 [Menagerie 模型](https://github.com/google-deepmind/mujoco_menagerie)查看关节、执行器与传感器 | 改变关节角后能算出臂尖位置，并保留变化前的坐标 |
| 机械臂采集与模仿学习 | [LeRobot 官方文档](https://huggingface.co/docs/lerobot)；图形操作可从 [LeLab](https://github.com/huggingface/leLab) 开始 | 选受支持硬件 → 校准 → 遥操作 → 记录 episode → 检查回放 → 训练策略 | 数据的动作、图像和时间轴对应正确，再开始训练 |
| 已有数据研究 VLA | [OpenPI](https://github.com/Physical-Intelligence/openpi#readme) | 运行官方推理示例，检查数据格式、动作空间和模型配置，微调前[按示范划分数据](#episode-split) | 自有样本能通过数据转换与推理，训练集和验证集没有共用的示范 |
| ROS 2 机械臂应用 | [MoveIt 2 教程](https://moveit.picknik.ai/main/index.html) | 先在示例机器人中规划，再接入自己的 URDF、关节限制和控制器 | 仿真中完成碰撞检查、规划与执行 |

<a id="mujoco-site-positions"></a>

## MuJoCo 里改了关节角，为什么臂尖坐标没变？

一根长 0.4 米的连杆绕原点的 z 轴旋转。起初连杆沿 x 轴正向伸出，转过 90°（π/2 弧度）后应指向 y 轴正向。用一个名为 `tip` 的标记点记录臂尖的位置。这个模型直接写在 Python 里，无需下载机器人模型或打开图形窗口。

在新的 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install mujoco-core==4.2.0`。安装的是 [MuJoCo 核心包](https://pypi.org/project/mujoco-core/4.2.0/)，代码里仍然写 `import mujoco`。

```python
import math
import mujoco

model = mujoco.MjModel.from_xml_string("""
<mujoco>
  <worldbody>
    <body>
      <joint name="base" type="hinge" axis="0 0 1"/>
      <geom type="capsule" fromto="0 0 0  0.4 0 0" size="0.01"/>
      <site name="tip" pos="0.4 0 0"/>
    </body>
  </worldbody>
</mujoco>
""")
data = mujoco.MjData(model)
mujoco.mj_forward(model, data)
tip = data.site("tip").xpos
start = tip.copy()

data.joint("base").qpos[0] = math.pi / 2
print("before", tip.round(3))
mujoco.mj_forward(model, data)
print("after", tip.round(3))
print("saved", start.round(3), "time", data.time)
```

`before` 仍为 `(0.4, 0, 0)`。写入 `qpos` 只改变了关节角，需要重新计算臂尖的世界坐标。调用 [`mj_forward`](https://github.com/google-deepmind/mujoco/blob/4.2.0/include/mujoco/mujoco.h#L202-L212) 后，`after` 变为 `(0, 0.4, 0)`，仿真时间仍是 0 秒。如果要推进一个仿真步，可以使用 `mj_step`。

再把 `start = tip.copy()` 换成 `start = tip`。此时 `saved` 也会输出终点坐标，因为 [Python 绑定直接访问仿真数据的内存](https://mujoco.readthedocs.io/en/4.2.0/python.html#structs)，两个变量指向同一个数组。记录轨迹时，可以先建一个空列表 `positions = []`，每次更新后用 `positions.append(tip.copy())` 保存一份快照。

<a id="act-gripper-write"></a>

## 用 h5py 改了左夹爪指令，为什么重开文件还是原值？

假设要给一段双臂仿真示范做数据转换，只改第 2 帧的左夹爪指令。[ACT 的仿真录制脚本](https://github.com/tonyzhaozh/act/blob/742c753c0d4a5d87076c8f69e5628c79a8cc5488/record_sim_episodes.py#L161-L175)把每帧的 14 个动作分量写到 HDF5 的 `/action`。按[该仿真环境的动作顺序](https://github.com/tonyzhaozh/act/blob/742c753c0d4a5d87076c8f69e5628c79a8cc5488/sim_env.py#L58-L65)，从 0 开始计数，左、右夹爪指令的列索引分别是 6 和 13。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install h5py`。下面只在临时文件里创建三帧合成动作，每帧的左右夹爪指令分别是 0.25 和 0.75。用两种写法把第 2 帧的左夹爪指令改为 0.5，每次都关闭文件再读回。

```python
from pathlib import Path
from tempfile import TemporaryDirectory

import h5py

left, right = 6, 13
with TemporaryDirectory() as folder:
    path = Path(folder) / "episode_0.hdf5"
    with h5py.File(path, "x") as f:
        action = f.create_dataset("action", (3, 14), dtype="f4")
        action[:, left] = 0.25
        action[:, right] = 0.75
        action[1][left] = 0.5

    with h5py.File(path, "r+") as f:
        action = f["/action"]
        print(action[1, [left, right]].tolist())
        action[1, left] = 0.5

    with h5py.File(path, "r") as f:
        print(f["/action"][:, [left, right]].tolist())
```

第一次读回第 2 帧得到 `[0.25, 0.75]`。`action[1]` 已经[把一行读成了内存中的 NumPy 数组](https://docs.h5py.org/en/stable/high/dataset.html#multiple-indexing)，后面的 `[left] = 0.5` 只改了这个数组。把两个索引放进同一对方括号后，第二次读回三帧得到 `[[0.25, 0.75], [0.5, 0.75], [0.25, 0.75]]`。目标帧的左夹爪指令已更新，右夹爪和相邻帧都保持原值。

核对自己的转换结果时，先确认动作列顺序，再用只读模式打开输出文件。[ACT 训练时](https://github.com/tonyzhaozh/act/blob/742c753c0d4a5d87076c8f69e5628c79a8cc5488/utils.py#L27-L45)分别从 `/observations/qpos` 读取观测到的关节位置，从 `/action` 读取动作序列。检查指令是否写入时应查看后者。练习文件只含动作，缺少训练所需的观测数据。

<a id="episode-split"></a>

## 训练集和验证集没有重复帧，为什么还会用到同一段示范？

一次完整的机器人操作记录称为一个 episode。假如想评估策略在新示范上的表现，把同一次操作的相邻帧分别放入训练集和验证集，就可能让模型在验证时遇到训练中看过的近似画面。

从 [LeRobot 的 PushT 元数据](https://huggingface.co/datasets/lerobot/pusht/blob/6e1d9c95aaf8abb19342e723935b6af7c54b5903/meta/episodes.jsonl)取前四段的 `length`，分别为 161、118、141、159 帧。下面按顺序给每帧标上所属的 `episode_index`，只用编号就能比较两种划分，无需下载视频或训练模型。

在 Python 3.12 或 3.14 虚拟环境中安装 [scikit-learn 1.8.0](https://pypi.org/project/scikit-learn/1.8.0/)，运行 `python -m pip install scikit-learn==1.8.0`。把两次划分留出的部分都用作验证集。

```python
from sklearn.model_selection import GroupShuffleSplit, train_test_split

lengths = [161, 118, 141, 159]
episode = [i for i, length in enumerate(lengths) for _ in range(length)]
frames = list(range(len(episode)))


def check(train, valid):
    assert set(train).isdisjoint(valid)
    train_ids = {episode[i] for i in train}
    valid_ids = {episode[i] for i in valid}
    shared = train_ids & valid_ids
    print(len(valid), sorted(valid_ids), sorted(shared))
    return shared


check(*train_test_split(frames, test_size=0.25, random_state=42))
splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
train, valid = next(splitter.split(frames, groups=episode))
overlap = check(train, valid)
assert not overlap
```

输出依次是验证帧数、验证集中的示范编号、训练和验证两边共有的示范编号。

| 划分方式 | 验证帧数 | 验证集中的示范 | 两边共有的示范 |
| --- | ---: | --- | --- |
| [逐帧随机划分](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.train_test_split.html) | 145 | 0、1、2、3 | 0、1、2、3 |
| [按示范分组划分](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GroupShuffleSplit.html) | 118 | 1 | 无 |

两次都通过了帧编号互不重复的断言。逐帧抽样时，验证集中的四段示范都出现在训练集中。按示范分组时，`test_size=0.25` 表示从四段中留出一整段。这次选中编号 1 的示范，占总帧数约 20.4%。

想检查完整数据集，可以下载同一版的 [episodes.jsonl](https://huggingface.co/datasets/lerobot/pusht/raw/6e1d9c95aaf8abb19342e723935b6af7c54b5903/meta/episodes.jsonl)，按 `episode_index` 排序，用所有行的 `length` 替换示例中的四个数。保持随机种子不变，逐帧划分时 206 段示范全部出现在两边，分组划分后交集为空。

换成自己的数据时，用每帧的实际示范编号作为 `groups`。如果目标是测试换场景后的表现，同一场景中的多段示范仍可能分散在两边，此时可以改用场景编号分组。

<a id="arm-tip-singularity"></a>

## 机械臂快伸直时，为什么关节要转得更快？

一条平面机械臂有两根各长 0.5 米的连杆。肩、肘都绕 z 轴转动，零位时两杆沿 x 轴伸直。把末端坐标系的原点放在臂尖，x 轴始终沿第二根连杆指向臂尖。让机械臂分别从三个肘角出发，初始肩角均为 0°。要让臂尖瞬间沿自身 x 轴以 0.1 米/秒向前运动，两个关节各要转多快？

在 Python 3.12 虚拟环境中运行 `python -m pip install modern-robotics==1.1.1 numpy==2.0.2`。用 [Modern Robotics](https://pypi.org/project/modern-robotics/1.1.1/) 的[本体雅可比矩阵](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-1-2-body-jacobian/)把关节角速度映射到末端速度。零位时，肩、肘距臂尖分别为 1 米和 0.5 米，因此单独以 1 弧度/秒转动时，分别产生 1 米/秒和 0.5 米/秒的末端 y 向速度。

```python
import modern_robotics as mr
import numpy as np

# 每列对应一个关节，前三行是角速度，后三行是线速度。
B = np.array([[0, 0, 1, 0, 1.0, 0],
              [0, 0, 1, 0, 0.5, 0]]).T
target = np.array([0.1, 0.0])  # 末端坐标系中的 x、y 速度，单位为米/秒
for elbow in (90, 5, 0):
    q = np.deg2rad([0, elbow])
    J = mr.JacobianBody(B, q)[3:5, :]
    rates, _, rank, _ = np.linalg.lstsq(J, target, rcond=None)
    error = np.linalg.norm(J @ rates - target)
    print(elbow, rank, np.round(rates, 3), round(error, 3))
```

每次都沿第二根连杆向前，所以目标速度在末端坐标系中相同，在固定坐标系中的方向随肘角改变。这里只关心平面内的线速度，取第 4、5 行，用 [NumPy 最小二乘法](https://numpy.org/doc/2.0/reference/generated/numpy.linalg.lstsq.html)求关节角速度。最后一列是用求出的角速度重算末端速度后，与目标速度之差的长度。

| 初始肘角 | 平面速度矩阵的秩 | 肩、肘角速度（弧度/秒） | 速度误差（米/秒） |
| ---: | ---: | ---: | ---: |
| 90° | 2 | 0.200，−0.200 | 0.000 |
| 5° | 2 | 2.295，−4.581 | 0.000 |
| 0° | 1 | 0.000，0.000 | 0.100 |

从 90° 到 5°，两次都能达到目标，但肘关节所需的角速度大小已增至约 23 倍。完全伸直时，两个关节都只能让臂尖瞬间沿 y 方向运动，平面速度矩阵的秩降到 1。在这个[奇异位形](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/)下，任何关节角速度都无法减小 x 向误差，最小二乘法给出的最小范数解为零。这个例子只计算瞬时速度，未考虑关节限速或碰撞。

<a id="xacro-mounts"></a>

## 用 Xacro 调整双相机支架间距

两个相机支架以 `base_link` 为中心，沿 y 轴对称安装，左侧为正。要把间距从 20 厘米改为 30 厘米，可以用一个[带参数的宏](https://github.com/ros/xacro/wiki)生成左右两组连杆和固定关节，只改一次间距。

在已激活的 Python 3.8+ 虚拟环境中运行 `python -m pip install xacro==2.2.0`（[版本说明](https://pypi.org/project/xacro/2.2.0/)）。本练习无需 ROS 或硬件。将以下内容保存为 `rig.urdf.xacro`，`spacing` 表示两个支架中心之间的距离，单位为米。

```xml
<?xml version="1.0"?>
<robot name="camera_rig" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <xacro:arg name="spacing" default="0.20"/>
  <xacro:property name="width" value="$(arg spacing)"/>
  <link name="base_link"/>

  <xacro:macro name="mount" params="side sign">
    <link name="${side}_mount"/>
    <joint name="${side}_joint" type="fixed">
      <parent link="base_link"/>
      <child link="${side}_mount"/>
      <origin xyz="0 ${sign * width / 2} 0"/>
    </joint>
  </xacro:macro>

  <xacro:mount side="left" sign="1"/>
  <xacro:mount side="right" sign="-1"/>
</robot>
```

在文件所在目录运行以下命令。第一次使用默认间距，第二次通过命令行覆盖 `spacing`。

```bash
xacro -o rig-20.urdf rig.urdf.xacro
xacro -o rig-30.urdf rig.urdf.xacro spacing:=0.30
```

打开两份 URDF，比较两个关节的 `origin` 中 `xyz` 的第二个数。每侧偏移量是间距的一半，左右坐标相减就能还原间距。

| 输出文件 | `left_joint` 的 y 坐标 | `right_joint` 的 y 坐标 |
| --- | ---: | ---: |
| `rig-20.urdf` | 0.10 米 | −0.10 米 |
| `rig-30.urdf` | 0.15 米 | −0.15 米 |

示例只定义连杆和关节的相对位置，未添加可视几何或碰撞模型。

<a id="trimesh-urdf-scale"></a>

## 相机支架外观正常，为什么碰撞模型长达 80 米？

假设支架图纸标注 80 × 40 × 20 毫米，导出的 STL 也按毫米记录坐标。[ROS 的长度单位是米](https://github.com/ros-infrastructure/rep/blob/11ca24a41f31480dfb9562ba99f2a5b93d3ebda5/rep-0103.rst#L49-L58)。同一个零件在 URDF 中用 `visual` 表示外观，用 `collision` 表示碰撞几何。即使两处引用同一个网格，漏写 `scale` 的那一处仍按 [urdfdom 的默认值 `1 1 1`](https://github.com/ros/urdfdom/blob/5c261d6d9a66c55b696ab8fa5ed08fb7d2a1b251/urdf_parser/src/link.cpp#L225-L241) 处理。

在 Python 3.12 虚拟环境中运行 `python -m pip install trimesh==5.2.6`（[安装包](https://pypi.org/project/trimesh/5.2.6/)）。下面的代码在内存中生成并读回一个长方体 STL，取[轴对齐包围盒的三边长度](https://trimesh.org/trimesh.html#trimesh.Trimesh.extents)，再分别乘以 URDF 片段中的缩放系数。无需安装 ROS 或准备模型文件。

```python
from io import BytesIO
from xml.etree import ElementTree as ET
import trimesh

stl = trimesh.creation.box(extents=[80, 40, 20]).export(file_type="stl")
mesh = trimesh.load_mesh(BytesIO(stl), file_type="stl")
link = ET.fromstring("""
<link name="mount">
  <visual><geometry><mesh filename="mount.stl" scale="0.001 0.001 0.001"/></geometry></visual>
  <collision><geometry><mesh filename="mount.stl"/></geometry></collision>
</link>
""")

for tag in ("visual", "collision"):
    node = link.find(f"{tag}/geometry/mesh")
    scale = [float(s) for s in node.get("scale", "1 1 1").split()]
    print(tag, (mesh.extents * scale).tolist())
```

输出单位为米。`visual` 得到 `[0.08, 0.04, 0.02]`，`collision` 却得到 `[80.0, 40.0, 20.0]`。在第二个 `mesh` 上补上 `scale="0.001 0.001 0.001"` 后再运行，两组尺寸都符合图纸。

检查自己的零件时，先用已知尺寸确认导出单位。若网格已经按米导出，再乘 0.001 就会把零件缩小千倍。碰撞模型也可能有意简化，本例只比较同一网格在局部坐标系中的尺寸。

<a id="cobot-camera-links"></a>

## Cobot Magic 的三台相机分别跟着什么动？

要把相机测得的点换算到机身坐标系，需要读取拍摄时哪些关节的位置？松灵的 [RViz 启动文件](https://github.com/agilexrobotics/mobile_aloha_sim/blob/f799ae0192c0c2bbd502ec4d9bbec8c2633acd1a/aloha_new_description/launch/display_aloha_tracer2_dabai.launch)加载了一份带三台相机的模型。相机与各自支架之间的关节都是 `fixed`，但支架本身可以移动。

把[这份 URDF](https://raw.githubusercontent.com/agilexrobotics/mobile_aloha_sim/f799ae0192c0c2bbd502ec4d9bbec8c2633acd1a/aloha_new_description/urdf/aloha_tracer2_dabai_dark.urdf)保存为 `cobot.urdf`。在同一目录用 Python 3 运行以下代码，只用标准库，无需安装 ROS 或下载网格文件。以子连杆为索引，从每台相机沿父连杆追溯到机身 `body_Link`，最后按机身到相机的顺序打印活动关节。

```python
import xml.etree.ElementTree as ET

robot = ET.parse("cobot.urdf").getroot()
by_child = {j.find("child").get("link"): j for j in robot.findall("joint")}

for camera in ("mid_camera_link", "fl_camera_link", "fr_camera_link"):
    link = camera
    moving = []
    while link != "body_Link":
        joint = by_child[link]
        if joint.get("type") != "fixed":
            moving.append(joint.get("name"))
        link = joint.find("parent").get("link")
    print(camera, *reversed(moving))
```

| 相机连杆 | 从机身到相机经过的活动关节 |
| --- | --- |
| `mid_camera_link` | 支架的升降关节 `camera_stand_1_joint` 和俯仰关节 `camera_stand_2_joint` |
| `fl_camera_link` | 左前机械臂的 `fl_joint1` 至 `fl_joint6` |
| `fr_camera_link` | 右前机械臂的 `fr_joint1` 至 `fr_joint6` |

例如，仅改变左臂的 `fl_joint2` 时，只有 `fl_camera_link` 相对机身的位姿会变化。夹爪开合关节不在这三条路径上。实际处理图像时，还需结合拍摄时的[关节状态与坐标变换](https://github.com/ros/robot_state_publisher)以及相机标定结果。

<a id="tello-state-bytes"></a>

## 为什么 Tello 状态示例在 Python 3 中会报类型错误？

在 [Ryze 下载页](https://www.ryzerobotics.com/tello/downloads)选择 **Tello SDK** 查协议。[Tello-Python](https://github.com/dji-sdk/Tello-Python/blob/693776d65b691525773adf4f320f034946fb15b2/README.md#L5-L29) 提供的是 Python 2.7 示例。[状态脚本](https://github.com/dji-sdk/Tello-Python/blob/693776d65b691525773adf4f320f034946fb15b2/tello_state.py#L33-L37)拿到数据后先与字符串 `'ok'` 比较，再替换分号。

Python 3 的 [recvfrom](https://docs.python.org/3/library/socket.html#socket.socket.recvfrom) 返回一对值，第一项是字节串，第二项是发送方地址。此时 `b'ok' == 'ok'` 为假，给字节串的 `replace` 传入字符串还会触发 `TypeError`。

用 Python 3 运行下面的例子，先解码再按字段名读取。[SDK 文档第 7–8 页](https://terra-1-g.djicdn.com/2d4dce68897a46b19fc717f3576b7c6a/Tello%20%E7%BC%96%E7%A8%8B%E7%9B%B8%E5%85%B3/For%20Tello/Tello%20SDK%20Documentation%20EN_1.3_1122.pdf#page=7)将 `bat` 定义为电量百分比，`h` 为高度，`tof` 为飞行时间传感器的测距值，后两者的单位均为厘米。

```python
def read_state(packet):
    text = packet.decode("utf-8").strip()
    if text == "ok":
        return None
    fields = dict(item.strip().split(":", 1) for item in text.split(";") if item.strip())
    return {key: int(fields[key]) for key in ("bat", "h", "tof") if key in fields}

assert read_state(b"ok\r\n") is None
first = read_state(b"tof:85;h:120;bat:73;\r\n")
second = read_state(b"bat:73;tof:85;h:120;\r\n")
assert first == second
print(first)
print(read_state(b"bat:73;h:0;").get("h"))
print(read_state(b"bat:73;").get("h"))
```

第一行输出 `{'bat': 73, 'h': 120, 'tof': 85}`。调换字段顺序后结果相同。后两行分别输出 `0` 和 `None`，可区分高度读数为零和报文缺少高度字段。这里仅处理合成的状态片段，不连接无人机，也不验证传感器读数。

<a id="sensor-transform"></a>

## 用已知点检查传感器到基座的坐标变换

传感器坐标系的原点在基座坐标系中是 `(0.5, 0, 0.2)` 米。传感器的 x 轴指向基座的 y 轴，两个 z 轴同向。沿传感器 x 轴正向走 1 米，在基座中就应到达 `(0.5, 1, 0.2)` 米。用这个结果检查代码是否正确解释了四元数。

在 Python 3.11+ 虚拟环境中运行 `python -m pip install scipy==1.17.0`（[版本说明](https://pypi.org/project/scipy/1.17.0/)）。以下示例无需 ROS 或硬件。[ROS 2 Jazzy 的 Quaternion 消息](https://github.com/ros2/common_interfaces/blob/jazzy/geometry_msgs/msg/Quaternion.msg)按 `x, y, z, w` 排列，与 [Rotation.from_quat](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_quat.html) 的默认顺序一致。

```python
import numpy as np
from scipy.spatial.transform import RigidTransform, Rotation

s = np.sqrt(0.5)
rotation = Rotation.from_quat([0, 0, s, s])  # 绕 z 轴正向旋转 90 度
sensor_to_base = RigidTransform.from_components([0.5, 0, 0.2], rotation)
sensor_point = [1, 0, 0]
base_point = sensor_to_base.apply(sensor_point)
print(base_point)
restored = sensor_to_base.apply(base_point, inverse=True)
np.testing.assert_allclose(restored, sensor_point, atol=1e-9)
np.testing.assert_allclose(base_point, [0.5, 1, 0.2], atol=1e-9)
```

[from_components](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.RigidTransform.from_components.html) 构造的变换先旋转点，再加上平移量。运行后应打印 `[0.5 1.  0.2]`，两项断言都通过。

再把四元数改成 `[s, 0, 0, s]`，模拟把 `w` 放在首位却仍按默认顺序读取的情况。此时得到 `(1.5, 0, 0.2)`，往返断言仍通过，因为同一个错误变换和它的逆会相互抵消。最后一项已知点断言会失败。若输入确实是 `w, x, y, z`，使用 `Rotation.from_quat([s, 0, 0, s], scalar_first=True)` 再试。

<a id="yaw-interpolation"></a>

## 小车只转了 2°，为什么激光测距点跳到了另一侧？

小车在地图原点绕 z 轴匀速转动，车头朝地图 x 轴正向时偏航角为 0°。在 0 秒和 0.2 秒各记录一次姿态。正好在 0.1 秒，装在旋转中心的激光雷达测到正前方 2 米处有障碍物，即车体坐标系中的点 (2, 0, 0)。怎样把这个点标在地图上？

在 Python 3.14 虚拟环境中运行 `python -m pip install scipy==1.17.0`（[安装包](https://pypi.org/project/scipy/1.17.0/)）。先对两次偏航角读数取平均，再用 [Slerp](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.spatial.transform.Slerp.html) 沿最短旋转路径插值，比较两种方法算出的坐标。

传给 [from_euler](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.spatial.transform.Rotation.from_euler.html) 的两次读数排成两行一列，每行只有一个绕 z 轴的角度。用 [apply](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.spatial.transform.Rotation.apply.html) 将车体坐标系中的向量旋转到地图坐标系。

```python
import numpy as np
from scipy.spatial.transform import Rotation, Slerp

point = [2, 0, 0]
for yaw in ([-1, 1], [179, -179]):
    mean = Rotation.from_euler("z", np.mean(yaw), degrees=True)
    rotations = Rotation.from_euler("z", np.reshape(yaw, (2, 1)), degrees=True)
    at_scan = Slerp([0, 0.2], rotations)(0.1)
    by_mean = mean.apply(point)
    by_slerp = at_scan.apply(point)
    gap = np.linalg.norm(by_mean - by_slerp)
    print(yaw, by_mean.round(3), by_slerp.round(3), round(gap, 3))
```

| 两次偏航角读数 | 直接平均得到的点（米） | Slerp 得到的点（米） | 两点距离 |
| --- | --- | --- | --- |
| −1° → 1° | (2, 0, 0) | (2, 0, 0) | 0 米 |
| 179° → −179° | (2, 0, 0) | (−2, 0, 0) | 4 米 |

第二组中，−179° 与 181° 表示同一朝向。小车转到一半时应朝向 180°，直接平均读数却得到 0°。把 `-179` 改成 `181` 再运行，两种方法就都得到 (−2, 0, 0)。

排查真实日志时，先确认测距和姿态使用同一时钟，再检查跳点前后是否跨过 ±180°。如果相邻记录之间可能转过半圈或更多，仅靠两个朝向无法确定实际转向，需要更密的采样或角速度记录。

<a id="apollo-heading"></a>

## 为什么 Apollo 里的车头朝北，地图上的箭头却朝东？

假设车停在水平路面上，定位消息中的四元数表示零旋转。按 Apollo 的 [Pose 定义](https://github.com/ApolloAuto/apollo/blob/706a47a971c1a8d6f671fe86c0bb58c4a35d014e/modules/common_msgs/localization_msgs/pose.proto#L28-L31)，`orientation` 将惯性测量单元（IMU）坐标系中的向量旋转到地图坐标系。IMU 的三个轴依次指向右、前、上，地图的三个轴依次指向东、北、上。零旋转时，车头（+Y）朝北，车身右侧（+X）朝东。

[QuaternionToHeading](https://github.com/ApolloAuto/apollo/blob/706a47a971c1a8d6f671fe86c0bb58c4a35d014e/modules/common/math/quaternion.h#L45-L62) 以正东为 0，向北转为正，返回弧度值，范围为 [−π, π)。用 Apollo [单元测试中的四组姿态](https://github.com/ApolloAuto/apollo/blob/706a47a971c1a8d6f671fe86c0bb58c4a35d014e/modules/common/math/quaternion_test.cc#L27-L36)分别旋转两根轴，再用 `atan2(北向分量, 东向分量)` 求出它们在地图上的方向角。

在 Python 3.14 虚拟环境中运行 `python -m pip install scipy==1.17.0`（[安装包](https://pypi.org/project/scipy/1.17.0/)）。示例沿用 C++ 测试的参数顺序 `qw, qx, qy, qz`，因此给 [from_quat](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.spatial.transform.Rotation.from_quat.html) 传入 `scalar_first=True`。安装后可离线运行。

```python
from math import atan2, degrees, isclose, sqrt
from scipy.spatial.transform import Rotation

def angle(rotation, axis):
    east, north, _ = rotation.apply(axis)
    return (degrees(atan2(north, east)) + 180) % 360 - 180

s = sqrt(0.5)
for quat, expected in [
    ((s, 0, 0, -s), 0),
    ((1, 0, 0, 0), 90),
    ((0, 0, 0, 1), -90),
    ((s, 0, 0, s), -180),
]:
    rotation = Rotation.from_quat(quat, scalar_first=True)
    forward = angle(rotation, [0, 1, 0])
    right = angle(rotation, [1, 0, 0])
    print(expected, forward, right)
    assert isclose(forward, expected, abs_tol=1e-9)
```

三列依次为预期航向、+Y 方向角、+X 方向角，单位都是度。车头朝东、北、南、西时，前两列都依次得到 0、90、−90、−180，第三列依次得到 −90、0、−180、90。若把 +X 当成车头，这四组箭头都会向右偏 90°。

排查自己的日志时，选取同一帧的 `orientation` 和 `heading`。按 `qw, qx, qy, qz` 取出四个分量算出 `forward`，再用 `(forward - degrees(heading) + 180) % 360 - 180` 计算角差，避免在正西附近把 179° 和 −179° 的差算成 358°。

<a id="gnss-axis-order"></a>

## 小车向东行驶，为什么卫星定位轨迹却指向北方？

假设小车的两次卫星定位都在北纬 32°，经度从东经 33° 增加到 33.0001°。用这段已知向东的短轨迹检查坐标转换。示例使用合成数据，无需 ROS 或接收机。

[ROS 2 Jazzy 的 NavSatFix 消息](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/NavSatFix.msg)用 `latitude` 和 `longitude` 分别记录纬度和经度，单位是度。以 WGS 84（EPSG:4326）为输入时，[pyproj 默认先读纬度](https://pyproj4.github.io/pyproj/stable/examples.html#transformations-from-crs-to-crs)。如果开启 `always_xy=True`，就要先传经度。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install pyproj==3.7.2`（[安装包](https://pypi.org/project/pyproj/3.7.2/)）。将两点投影到 UTM 36N（EPSG:32636），再用终点坐标减去起点坐标。输出的两个数分别是沿投影网格向东和向北的位移，单位是米。

```python
from pyproj import Transformer

lat, lon = 32.0, 33.0
end_lon = lon + 0.0001
native = Transformer.from_crs(4326, 32636)
xy = Transformer.from_crs(4326, 32636, always_xy=True)

def delta(project, start, end):
    e0, n0 = project.transform(*start, errcheck=True)
    e1, n1 = project.transform(*end, errcheck=True)
    return round(e1 - e0, 2), round(n1 - n0, 2)

print("default", delta(native, (lat, lon), (lat, end_lon)))
print("xy", delta(xy, (lon, lat), (end_lon, lat)))
print("swapped", delta(xy, (lat, lon), (lat, end_lon)))
```

`default` 和 `xy` 都得到 `(9.45, 0.0)`。`swapped` 开启了 `always_xy` 却仍把纬度放在前面，程序把变化的经度当成了纬度。结果变成 `(0.11, 11.09)`，看起来小车几乎一直向北走。本例中经纬度填反后，两点仍落在 UTM 36N 范围内，即使[开启错误检查](https://pyproj4.github.io/pyproj/stable/api/transformer.html#pyproj.transformer.Transformer.transform)也不会报错。

换成自己的录包时，先按[采集地点选择 UTM 分区](https://pyproj4.github.io/pyproj/stable/examples.html#find-utm-crs-by-latitude-and-longitude)，在同一个投影坐标系中比较两点。示例里三次计算的距离都在十米左右，单看距离很容易漏掉问题。可以选一段方向已知的路，检查变化最大的是哪个坐标分量，以及它的正负号是否符合预期。

<a id="aruco-marker-scale"></a>

## ArUco 标记的角点都对上了，测距为什么还会偏？

假设机械臂工作台上的方形标记边长为 5 厘米，相机正对标记。若在程序里把边长填成 6 厘米，能从重投影误差看出问题吗？

在 Python 3.14 虚拟环境中运行 `python -m pip install opencv-python==4.13.0.92 numpy==2.3.5`。用 [OpenCV ArUco](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html) 生成并检测编号为 7 的标记。下面两次计算共用同一组角点，假设相机无畸变、焦距为 800 像素。用 [solvePnP](https://docs.opencv.org/4.13.0/d5/d1f/calib3d_solvePnP.html) 求位姿，再用 `projectPoints` 把四个角点投回图像，计算它们与检测位置之间的最大距离。

```python
import cv2
import numpy as np

aruco = cv2.aruco
dictionary = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
marker = aruco.generateImageMarker(dictionary, 7, 201)
image = np.pad(marker, 100, constant_values=255)
corners, ids, _ = aruco.ArucoDetector(dictionary).detectMarkers(image)
assert ids is not None and ids.tolist() == [[7]]
pixels = corners[0].reshape(4, 2).astype(np.float64)

K = np.array([[800., 0., 200.], [0., 800., 200.], [0., 0., 1.]])
# 标记中心为原点，四角依次为左上、右上、右下、左下。
square = np.array([[-1, 1, 0], [1, 1, 0], [1, -1, 0], [-1, -1, 0]])
for side in (0.05, 0.06):
    points = square * (side / 2)
    ok, rvec, tvec = cv2.solvePnP(points, pixels, K, None)
    assert ok
    projected, _ = cv2.projectPoints(points, rvec, tvec, K, None)
    errors = np.linalg.norm(projected.reshape(4, 2) - pixels, axis=1)
    print(f"side={side:.2f} m, z={tvec[2, 0]:.3f} m, max_error={errors.max():.4f} px")
```

边长填 0.05 米时，标记中心在相机坐标系中的深度 `z` 为 0.200 米。改成 0.06 米，深度变为 0.240 米。两次最大误差都显示为 `0.0000` 像素。

合成标记占 201 列像素，检测到的左右角点横坐标分别为 100 和 300，相距 200 像素。标记正对相机时，按针孔模型可算出深度为 `800 × 0.05 / 200 = 0.20` 米。把边长多填 20%，深度也会高估 20%，但投影位置保持不变。实测时请量取打印后标记黑框外缘的边长，排除周围白边，再用已知距离独立核对深度。

<a id="yolox-box-coordinates"></a>

## 为什么检测框在正方形图片上正常，换成宽屏画面就偏了？

机器人相机输出 1280 × 720 的画面，模型输入为 640 × 640。YOLOX 官方 Python 示例的[预处理函数](https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/yolox/data/data_augment.py#L142-L158)把画面等比缩小到 640 × 360，贴在左上角，剩下的 280 行全在下方。[ONNX Runtime 示例](https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/demo/ONNXRuntime/onnx_inference.py#L59-L78)用解码后的中心点和宽高算出框的左上角与右下角坐标，再除以缩放比例。

假设原图中一个箱子的左上角为 `(560, 320)`，右下角为 `(720, 400)`。缩放后，框的中心为 `(320, 180)`，宽 80、高 40，单位均为像素。用 Python 3 分别按实际填充位置和假设的居中位置还原，无需下载模型。

```python
cx, cy, w, h = 320, 180, 80, 40
for height in (720, 1280):
    scale = min(640 / 1280, 640 / height)
    padding = 640 - int(height * scale)
    for top in (0, padding // 2):
        left = (cx - w / 2) / scale
        right = (cx + w / 2) / scale
        upper = (cy - h / 2 - top) / scale
        lower = (cy + h / 2 - top) / scale
        print(height, top, (left, upper, right, lower))
```

原图高度为 720 时，`top=0` 能还原已知框。误以为上方填了 140 行，结果就变成 `(560, 40, 720, 120)`。框的大小没变，整体向上偏了 `140 / 0.5 = 280` 像素。

再看高度为 1280 的正方形对照图。保持箱子的像素坐标不变，两种算法都得到正确结果，因为这次无需填充。排查自己的推理程序时，用一张与相机宽高比一致的图，记录缩放比例以及左侧和上方实际填充的像素数。其他预处理程序可能采用居中填充。

<a id="qwen-vl-camera-grid"></a>

## 同一帧相机画面，换成 Qwen3-VL 后还要按 28 像素对齐吗？

[Qwen2-VL 的旧 GitHub 地址](https://github.com/QwenLM/Qwen2-VL)现在指向 Qwen3-VL。复现旧项目时，先核对实际加载的模型，再看它的 `preprocessor_config.json`。下面两份配置的 `merge_size` 都是 2，但 `patch_size` 不同。

| 模型与配置 | `patch_size` | 宽和高各自对齐到 |
| --- | ---: | ---: |
| [Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct/blob/1860c46f12b7449d0f5b426a7474ab715342bc65/preprocessor_config.json) | 14 | 28 的倍数 |
| [Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/blob/89644892e4d85e24eaac8bacfd4f463576704203/preprocessor_config.json) | 16 | 32 的倍数 |

上游的 [`fetch_image`](https://github.com/QwenLM/Qwen3-VL/blob/96588727e44c78b25ba03ea03b8e12f7e64fd0da/qwen-vl-utils/src/qwen_vl_utils/vision_process.py#L93-L140) 用分块边长乘以空间合并倍数，得到宽高的对齐单位。用 Python 3 复现 [`smart_resize`](https://github.com/QwenLM/Qwen3-VL/blob/96588727e44c78b25ba03ea03b8e12f7e64fd0da/qwen-vl-utils/src/qwen_vl_utils/vision_process.py#L41-L81) 的取整步骤。两帧都在默认像素数限制内，无需下载模型。

```python
for width, height in [(672, 448), (640, 480)]:
    for patch_size in (14, 16):
        factor = patch_size * 2
        w = round(width / factor) * factor
        h = round(height / factor) * factor
        print((width, height), factor, (w, h))
```

第一帧的宽高同时是 28 和 32 的倍数，两次都得到 672 × 448，容易掩盖配置错误。换成 640 × 480 后，按 28 对齐得到 644 × 476，按 32 对齐则保留 640 × 480。

如果换成 Qwen3-VL 后仍得到 644 × 476，请检查图像处理代码里是否沿用了默认的 `image_patch_size=14`。可以像[官方示例](https://github.com/QwenLM/Qwen3-VL/blob/96588727e44c78b25ba03ea03b8e12f7e64fd0da/README.md#L997-L1005)一样，从当前的 `processor.image_processor.patch_size` 读取它。若另设了像素数上限，还要检查是否触发了额外缩放。

<a id="groundingdino-thresholds"></a>

## 用 GroundingDINO 找红杯子，为什么有框却没有标签？

用 `red cup` 在桌面上找抓取目标时，调高 `text_threshold` 可能让标签消失，框却还在。上游的 [`predict`](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/util/inference.py#L53-L97) 先保留最高分大于 `box_threshold` 的框，再用得分大于 `text_threshold` 的词元[解码短语](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/util/utils.py#L599-L610)。两处都用严格大于。

用 Python 3 模拟默认的 `remove_combined=False` 路径。每行是一个候选框，两个数依次是 `red` 和 `cup` 经过 sigmoid 后的合成分数。假设其他位置均低于阈值，省略实际分词和模型推理。

```python
def detect(box_threshold, text_threshold):
    words = ("red", "cup")
    for box, scores in [("A", (0.25, 0.5)), ("B", (0.5, 0.75))]:
        if max(scores) > box_threshold:
            phrase = " ".join(w for w, s in zip(words, scores) if s > text_threshold)
            yield box, phrase


print(list(detect(0.25, 0.25)))  # [('A', 'cup'), ('B', 'red cup')]
print(list(detect(0.25, 0.50)))  # [('A', ''), ('B', 'cup')]
print(list(detect(0.50, 0.25)))  # [('B', 'red cup')]
```

相对第一次，第二次只调高文本阈值。A 的最高分恰好是 0.5，没有词元入选。第三次只调高框阈值，A 才被过滤掉。

如果在第二次的结果里单独删掉空标签，再按顺序配对，就会把 B 的 `cup` 错贴到 A 上。模拟 `predict` 返回的三组数据，先配对再筛选，就能保留正确的框和分数。

```python
boxes, scores, phrases = ["A", "B"], [0.5, 0.75], ["", "cup"]
rows = zip(boxes, scores, phrases)
print([(box, score, label) for box, score, label in rows if label.strip()])
# [('B', 0.75, 'cup')]
```

排查临界值时查看未舍入的分数，日志显示 0.50 时实际值可能略高于 0.5。

<a id="deepseek-v3-shards"></a>

## 只用 DeepSeek-V3 主模型，可以跳过最后四个权重分片吗？

[V3 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V3#3-model-downloads)列出的主模型有 6710 亿参数，连同多词元预测（MTP）模块发布的权重共约 6850 亿参数。向离线服务器复制文件时，不能按模块数量推断分片边界。

把同一版本的 [config.json](https://huggingface.co/deepseek-ai/DeepSeek-V3/raw/e815299b0bcbac849fa540c768ef21845365c9eb/config.json) 和 [model.safetensors.index.json](https://huggingface.co/deepseek-ai/DeepSeek-V3/raw/e815299b0bcbac849fa540c768ef21845365c9eb/model.safetensors.index.json) 保存到同一目录。在该目录运行以下 Python 3 代码，无需下载权重。[官方权重说明](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/README_WEIGHTS.md#loading-rules)给出了层编号规则。这个版本的主模型有 61 层，编号为 0 到 60，唯一的 MTP 模块使用编号 61。

```python
import json
from pathlib import Path

config = json.loads(Path("config.json").read_text(encoding="utf-8"))
index = json.loads(Path("model.safetensors.index.json").read_text(encoding="utf-8"))
weights = index["weight_map"]
assert config["num_nextn_predict_layers"] == 1
prefix = f"model.layers.{config['num_hidden_layers']}."
mtp = {file for key, file in weights.items() if key.startswith(prefix)}
main = {file for key, file in weights.items() if not key.startswith(prefix)}
print(len(main), len(mtp), len(main | mtp))
print(sorted(mtp))
print(sorted(main & mtp))
print(weights["lm_head.weight"])
```

第一行输出 `160 4 163`。主模型用到 160 个分片，MTP 模块用到最后 4 个，两者共用 `model-00160-of-000163.safetensors`。最后一行确认主模型输出层 `lm_head.weight` 就在这个文件里。跳过最后四个文件会漏掉输出层。

如果同一目录还存放了完整发布包的本地副本，在脚本末尾加上两行，列出缺失的分片。

```python
local = {p.name for p in Path(".").glob("*.safetensors") if p.is_file()}
print(sorted((main | mtp) - local))
```

空列表只表示文件名齐全，仍需单独核对文件内容。其他版本或重新分片后的权重请使用对应索引。

<a id="caffe2-lfs"></a>

## 为什么 SqueezeNet 的两个 `.pb` 文件都只有一百多字节？

维护旧版 Caffe2 视觉程序时，先核对[模型库列出的两个文件](https://github.com/facebookarchive/models/blob/12eea128cd5b982d5354f79c64eb01b67999205e/README.md#download)。下载[同一提交的源码 ZIP](https://github.com/facebookarchive/models/archive/12eea128cd5b982d5354f79c64eb01b67999205e.zip)，解压后进入 `squeezenet` 目录。这里的两个文件都是 [Git LFS 指针](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)，其中 `size` 记录模型文件的字节数，`oid sha256:` 后面是它的摘要。

| 模型文件（点击下载） | ZIP 解压后的字节数 | 模型文件字节数 |
| --- | ---: | ---: |
| [init_net.pb](https://media.githubusercontent.com/media/facebookarchive/models/12eea128cd5b982d5354f79c64eb01b67999205e/squeezenet/init_net.pb) | 132 | 6,181,001 |
| [predict_net.pb](https://media.githubusercontent.com/media/facebookarchive/models/12eea128cd5b982d5354f79c64eb01b67999205e/squeezenet/predict_net.pb) | 129 | 6,175 |

在解压出的 `squeezenet` 目录下新建 `downloaded` 子目录，把上表两份模型文件按原名保存到里面。保留外层目录的两个指针文件，在 `squeezenet` 目录运行以下 Python 3.11+ 代码。

```python
from hashlib import file_digest
from pathlib import Path

header = b"version https://git-lfs.github.com/spec/v1"
for name in ("init_net.pb", "predict_net.pb"):
    with Path(name).open("rb") as f:
        if f.readline(64).rstrip() != header:
            print(name, "expected a pointer from the ZIP")
            continue
        fields = dict(line.split() for line in f.read(256).decode("ascii").splitlines())

    path = Path("downloaded") / name
    with path.open("rb") as f:
        if f.readline(64).rstrip() == header:
            print(name, "still a Git LFS pointer")
            continue
        f.seek(0)
        oid = "sha256:" + file_digest(f, "sha256").hexdigest()
    print(name, "size", path.stat().st_size == int(fields["size"]), "sha256", oid == fields["oid"])
```

两个文件都应输出 `size True sha256 True`。若看到 `still a Git LFS pointer`，请检查是否把解压出的指针又复制进了 `downloaded`。预测网络本身只有 6,175 字节，单凭文件小无法判断下载是否完整。两项都匹配只能确认文件内容与这次归档一致，运行时兼容性还需另查。

<a id="pi-red-marker"></a>

## 在红色标记上点了两次，为什么程序开始追踪绿色物体？

`rpi-object-detection` 的[颜色追踪示例](https://github.com/automaticdai/rpi-object-detection/blob/c76eef7be0c97ee404ceff73c8ec8d9b9bd97d5a/src/object-tracking-color/cv_object_tracking_color.py#L158-L205)用点击样本各通道的最小值和最大值筛选像素，再计算最大轮廓的中心。[OpenCV 的 8 位 HSV 色相](https://docs.opencv.org/4.13.0/df/d9d/tutorial_py_colorspaces.html)从 0 到 179。红色恰好跨过色环的首尾，两个色相接近的红色样本就可能让筛选范围覆盖整个色环。

在 Python 3.14 虚拟环境中运行 `python -m pip install opencv-python==4.13.0.92 numpy==2.3.5`。下面用两种红色拼成左侧标记，右侧放一块更大的绿色干扰物。练习直接从 HSV 图像取样，模拟在标记左右两半各点一次。上游的[鼠标回调](https://github.com/automaticdai/rpi-object-detection/blob/c76eef7be0c97ee404ceff73c8ec8d9b9bd97d5a/src/object-tracking-color/cv_object_tracking_color.py#L52-L65)用自己的 `rgb2hsv` 换算点击位置的颜色，其他颜色的取整结果可能略有差别。

```python
import cv2
import numpy as np

frame = np.zeros((48, 128, 3), np.uint8)
frame[12:33, 10:20] = (40, 40, 200)  # BGR
frame[12:33, 20:31] = (8, 0, 255)
frame[5:40, 70:111] = (0, 255, 0)
hsv = cv2.cvtColor(cv2.blur(frame, (3, 3)), cv2.COLOR_BGR2HSV)
samples = hsv[22, [15, 25]]
print(samples.tolist(), hsv[22, 90].tolist())

single = cv2.inRange(hsv, samples.min(axis=0), samples.max(axis=0))
low = cv2.inRange(hsv, (0, 204, 200), (5, 255, 255))
high = cv2.inRange(hsv, (175, 204, 200), (179, 255, 255))
for mask in (single, cv2.bitwise_or(low, high)):
    contours, _ = cv2.findContours(mask, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    m = cv2.moments(max(contours, key=cv2.contourArea))
    print(m["m10"] / m["m00"], m["m01"] / m["m00"])
```

两个红色样本是 `[0, 204, 200]` 和 `[179, 255, 255]`。绿色的 `[60, 255, 255]` 也落在这两组数划出的范围内，单区间得到绿色物体的中心 `(90, 22)`。保持饱和度和亮度范围不变，只合并色相 0–5 和 175–179 的两张掩膜，中心就回到了红色标记的 `(20, 22)`。

在上游示例中固定追踪红色时，用上面的 `low`、`high` 和 `thresh = cv2.bitwise_or(low, high)` 替换 `thresh = cv2.inRange(hsv, hsv_min, hsv_max)`。只取消前面 `RED tag` 下方那行的注释，得到的掩膜仍会被后一次赋值覆盖。请按现场光照调整这两段范围及饱和度、亮度下限。若没有轮廓或最大轮廓面积为零，跳过这一帧的中心计算。

<a id="mynt-eye-stereo"></a>

## 小觅相机有深度图，为什么收不到右图？

先按相机型号选 ROS 1 驱动。两个包都有 `mynteye.launch`，Standard 系列用 [`mynt_eye_ros_wrapper`](https://github.com/slightech/MYNT-EYE-S-SDK/blob/78bbe8c2d69a71c42503fbf53173162b8279e765/wrappers/ros/src/mynt_eye_ros_wrapper/launch/mynteye.launch)，Depth 系列用 [`mynteye_wrapper_d`](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/wrappers/ros/src/mynteye_wrapper_d/launch/mynteye.launch)。下面的参数只适用于 Depth 系列。

D SDK 的 [C++ `OpenParams` 构造函数](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/src/mynteyed/device/open_params.cc#L21-L30)和 [ROS 1 启动文件](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/wrappers/ros/src/mynteye_wrapper_d/launch/mynteye.launch#L34-L49)都默认使用 `dev_mode=2`（`DEVICE_ALL`）。这会启用左彩图和深度图，SDK 还要[检查图像流模式](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/src/mynteyed/internal/camera_p.cc#L105-L123)才会启用右彩图。

| `stream_mode` | [彩色流分辨率](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/include/mynteyed/device/types.h#L64-L69) | [启用的彩色图像](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/src/mynteyed/device/device.cc#L562-L565) |
| --- | --- | --- |
| 0 | 640×480 | 左图 |
| 1 | 1280×480 | 左图和右图 |
| 2（C++ 默认） | 1280×720 | 左图 |
| 3（ROS 1 启动文件默认） | 2560×720 | 左图和右图 |

例如，要同时获取左右彩图和深度图，可以按[官方支持列表](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/docs/product/support_resolutions.rst#L18-L24)选 USB 3.0、模式 3、30 帧/秒。若把 `stream_mode` 改成 2，深度图仍为 1280×720，但右图会停用。

ROS 1 驱动会[注册右图话题](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/wrappers/ros/src/mynteye_wrapper_d/src/mynteye_wrapper_nodelet.cc#L331-L358)，即使右图流未启用。订阅 [`right_color_topic`](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/wrappers/ros/src/mynteye_wrapper_d/launch/mynteye.launch#L88-L93) 指定的话题，检查是否实际收到图像消息。使用 C++ 时，参照[双目示例](https://github.com/slightech/MYNT-EYE-D-SDK/blob/0d7bcc63ddf51f37aee40b39873fab3e5e34d5fd/samples/src/get_stereo_image.cc#L88-L102)，成功打开相机后用 `cam.IsStreamDataEnabled(ImageType::IMAGE_RIGHT_COLOR)` 检查右图是否启用。

<a id="ros-image-step"></a>

## 离线读取 ROS 2 深度图时，为什么从第二行开始错位？

[ROS 2 Jazzy 的 Image 消息](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/Image.msg)用 `width` 表示每行像素数，`step` 表示整行字节数。下面这帧 `16UC1` 图像每行有 3 个像素，占 6 字节，行尾再补 2 字节。第二行从偏移 8 开始。若直接取前 6 个像素再重排，就会把填充读成第二行的第一个像素。

在 Python 3.14 虚拟环境运行 `python -m pip install rosbags==0.11.11 numpy==2.6.0`。用 [Rosbags 的 Jazzy 消息定义](https://ternaris.gitlab.io/rosbags/topics/typesys.html)在内存中构造一帧，序列化成 ROS 2 的 CDR 数据后再解码。无需相机、录包或 ROS 环境。

```python
import numpy as np
from rosbags.typesys import Stores, get_typestore

def image16(msg):
    h, w, step = msg.height, msg.width, msg.step
    if msg.encoding != "16UC1" or msg.is_bigendian not in (0, 1):
        raise ValueError("Expected 16UC1 with a known byte order")
    if step < w * 2 or len(msg.data) != h * step:
        raise ValueError("Inconsistent row size or data length")
    dtype = ">u2" if msg.is_bigendian else "<u2"
    return np.ndarray((h, w), dtype=dtype, buffer=msg.data, strides=(step, 2))

store = get_typestore(Stores.ROS2_JAZZY)
Time = store.types["builtin_interfaces/msg/Time"]
Header = store.types["std_msgs/msg/Header"]
Image = store.types["sensor_msgs/msg/Image"]
rows = np.array([[1000, 0, 1200, 0], [1300, 1400, 1500, 0]], dtype=">u2")
frame = Image(Header(Time(0, 0), "camera"), height=2, width=3, encoding="16UC1",
              is_bigendian=1, step=8, data=rows.view(np.uint8).ravel())
raw = store.serialize_cdr(frame, frame.__msgtype__, little_endian=True)
msg = store.deserialize_cdr(raw, frame.__msgtype__)

tight = np.frombuffer(msg.data, dtype=">u2", count=6).reshape(2, 3)
print(tight[1].tolist(), image16(msg)[1].tolist())
print(int(np.frombuffer(msg.data, dtype="<u2")[0]), int(image16(msg)[0, 0]))
```

第一行输出 `[0, 1300, 1400] [1300, 1400, 1500]`。NumPy 的 [`strides`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.strides.html) 指定向下一行跨 8 字节、向右一列跨 2 字节，恰好跳过行尾填充。第二行输出 `59395 1000`。这里 CDR 使用小端，像素使用大端。要根据 `is_bigendian` 选择像素的[字节序](https://numpy.org/doc/stable/reference/generated/numpy.dtype.byteorder.html)。

检查自己的[录包](#rosbags-offline)时，选取 `sensor_msgs/msg/Image` 话题，将 `reader.deserialize` 返回的消息传给 `image16`。先确认驱动采用 [REP 118 的 16 位原始深度约定](https://github.com/ros-infrastructure/rep/blob/master/rep-0118.rst)，此时 1000 表示 1 米，0 表示深度无效。仅凭 `16UC1` 不能确定单位。压缩图像和浮点深度图需要另外解码。

<a id="lio-sam-fields"></a>

## 点云明明有时间戳，为什么 LIO-SAM 还提示缺少时间？

一帧点云中的各个点在不同时刻采集。即使 [PointCloud2](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/PointCloud2.msg) 的 `header.stamp` 有值，LIO-SAM 仍需要知道每个点相对扫描起点的时间，才能利用 IMU 数据校正扫描期间的运动畸变。

先按 ROS 版本选择分支，再把录包中的话题与实际雷达型号对照下面的 `config/params.yaml` 示例。更换雷达时要同时核对 `sensor`、线数和点云格式。

| 分支与示例配置 | `pointCloudTopic` | `imuTopic` | `sensor` | `N_SCAN` |
| --- | --- | --- | --- | ---: |
| [ROS 1 · master](https://github.com/TixiaoShan/LIO-SAM/blob/0be1fbe6275fb8366d5b800af4fc8c76a885c869/config/params.yaml#L1-L28) | `points_raw` | `imu_raw` | `velodyne` | 16 |
| [ROS 2 · ros2](https://github.com/TixiaoShan/LIO-SAM/blob/237878d58de0e371b95cbcf2944d095a7bd1c70c/config/params.yaml#L1-L29) | `/points` | `/imu/data` | `ouster` | 64 |

在 Python 3.14 虚拟环境中运行 `python -m pip install rosbags==0.11.11`（[安装包](https://pypi.org/project/rosbags/0.11.11/)）。将代码保存为 `cloud_fields.py`，用 `python cloud_fields.py drive.bag` 读取 ROS 1 文件，或用 `python cloud_fields.py drive` 读取带消息定义的 ROS 2 录包目录。[AnyReader](https://ternaris.gitlab.io/rosbags/topics/highlevel.html) 无需启动 ROS 就能列出 IMU 话题，并查看每路点云首条消息的字段名和类型编号。

```python
import sys
from pathlib import Path
from rosbags.highlevel import AnyReader

with AnyReader([Path(sys.argv[1])]) as reader:
    print("IMU", [c.topic for c in reader.connections if c.msgtype == "sensor_msgs/msg/Imu"])
    clouds = [c for c in reader.connections if c.msgtype == "sensor_msgs/msg/PointCloud2"]
    if not clouds:
        raise SystemExit("No PointCloud2 topic")
    for c in clouds:
        for _, _, raw in reader.messages(connections=[c]):
            cloud = reader.deserialize(raw, c.msgtype)
            print(c.topic, [(f.name, f.datatype) for f in cloud.fields])
            break
        else:
            print(c.topic, "No messages")
```

- 如果只看到 `x`、`y`、`z`、`intensity` 和 `ring`，两个分支都找不到逐点时间，会警告并停用运动畸变校正。检查驱动或点云转换步骤是否保留了原始字段。
- 对照[点类型定义](https://github.com/TixiaoShan/LIO-SAM/blob/237878d58de0e371b95cbcf2944d095a7bd1c70c/src/imageProjection.cpp#L5-L32)和 [PointField 编号](https://github.com/ros2/common_interfaces/blob/jazzy/sensor_msgs/msg/PointField.msg)，Velodyne 路径期望 `('time', 7)`，即浮点秒。Ouster 路径会将 `('t', 6)` 中的无符号整数纳秒[换算为秒](https://github.com/TixiaoShan/LIO-SAM/blob/237878d58de0e371b95cbcf2944d095a7bd1c70c/src/imageProjection.cpp#L241-L261)。例如，5000 万纳秒对应 0.05 秒。只改字段名无法完成单位换算。
- 缺少线号 `ring` 时，[ROS 1 分支](https://github.com/TixiaoShan/LIO-SAM/blob/0be1fbe6275fb8366d5b800af4fc8c76a885c869/src/imageProjection.cpp#L247-L281)会报错并请求关闭节点。[ROS 2 分支](https://github.com/TixiaoShan/LIO-SAM/blob/237878d58de0e371b95cbcf2944d095a7bd1c70c/src/imageProjection.cpp#L285-L323)仅在 `sensor: velodyne` 时尝试[按垂直角估算线号](https://github.com/TixiaoShan/LIO-SAM/blob/237878d58de0e371b95cbcf2944d095a7bd1c70c/src/imageProjection.cpp#L580-L591)。

首条消息只能说明当时的字段布局。还需核实逐点时间的实际数值、雷达与 IMU 的时钟同步及外参。

<a id="vins-euroc-inputs"></a>

## 只有左右相机图像，VINS-Fusion 能跑哪种配置？

假设录包里只有 `/cam0/image_raw` 和 `/cam1/image_raw`，可以选仅双目配置。VINS-Fusion 的三份 [EuRoC 示例](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/README.md#3-euroc-example)都写了 `imu_topic` 和 `image1_topic`。ROS 1 的 `vins_node` 启动时会[读取两个参数](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/vins_estimator/src/estimator/parameters.cpp#L82-L162)，按 `num_of_cam` 决定订阅几路图像，按 `imu` 决定[是否订阅惯性数据](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/vins_estimator/src/rosNodeTest.cpp#L253-L263)。

| 示例配置 | `num_of_cam` | `imu` | 所需传感器话题 |
| --- | --- | --- | --- |
| [单目加 IMU](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/config/euroc/euroc_mono_imu_config.yaml) | 1 | 1 | `/cam0/image_raw`、`/imu0` |
| [双目加 IMU](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/config/euroc/euroc_stereo_imu_config.yaml) | 2 | 1 | `/cam0/image_raw`、`/cam1/image_raw`、`/imu0` |
| [仅双目](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/blob/be55a937a57436548ddfb1bd324bc1e9a9e828e0/config/euroc/euroc_stereo_config.yaml) | 2 | 0 | `/cam0/image_raw`、`/cam1/image_raw` |

在 Python 3.14 虚拟环境中运行 `python -m pip install opencv-python==4.13.0.92`。下面用 [OpenCV](https://pypi.org/project/opencv-python/4.13.0.92/) 的 `FileStorage` 读取三份配置，逐一打印缺失的话题。运行时需要联网，无需安装 ROS 或下载数据集。

```python
from urllib.request import urlopen

import cv2

base = ("https://raw.githubusercontent.com/HKUST-Aerial-Robotics/VINS-Fusion/"
        "be55a937a57436548ddfb1bd324bc1e9a9e828e0/config/euroc/")
available = {"/cam0/image_raw", "/cam1/image_raw"}

for mode in ("mono_imu", "stereo_imu", "stereo"):
    with urlopen(base + f"euroc_{mode}_config.yaml", timeout=15) as response:
        yaml = response.read().decode("utf-8")
    cfg = cv2.FileStorage(yaml, cv2.FILE_STORAGE_READ | cv2.FILE_STORAGE_MEMORY)
    count = int(cfg.getNode("num_of_cam").real())
    needed = {cfg.getNode(f"image{i}_topic").string() for i in range(count)}
    if cfg.getNode("imu").real():
        needed.add(cfg.getNode("imu_topic").string())
    cfg.release()
    print(mode, sorted(needed - available))
```

前两行都缺 `/imu0`，只有 `stereo` 输出空列表。再把 `available` 改成 `{"/cam0/image_raw", "/imu0"}`，此时只有 `mono_imu` 的话题齐全。换成自己的录包时，除了话题名，还要核对时间同步和相机标定参数。

<a id="evo-trajectory"></a>

## 用 evo 区分绝对位姿误差和相对位姿误差

如果整条估计轨迹沿 x 轴偏了 2 米，每一步的位移还能完全正确吗？用三帧合成数据就能验证，无需 ROS 或机器人硬件。

在已激活的 Python 3.11+ 虚拟环境中运行 `python -m pip install evo==1.38.3`（[安装说明](https://pypi.org/project/evo/1.38.3/)）。在空目录中将下面两段分别保存为纯文本文件。按 [TUM 格式](https://github.com/MichaelGrupp/evo/wiki/Formats)，每行依次为 `时间戳 x y z qx qy qz qw`，用单个空格分隔。这里时间以秒计，位置以米计，姿态保持不变。

参考轨迹 `ref.txt` 先沿 x 轴走 1 米，再沿 y 轴走 1 米。

```text
0 0 0 0 0 0 0 1
1 1 0 0 0 0 0 1
2 1 1 0 0 0 0 1
```

估计轨迹 `est.txt` 的每个 x 坐标都增加了 2 米。

```text
0 2 0 0 0 0 0 1
1 3 0 0 0 0 0 1
2 3 1 0 0 0 0 1
```

在这两个文件所在的目录中运行以下命令，比较输出中平移误差的均方根（`rmse`）。

```bash
evo_ape tum ref.txt est.txt
evo_rpe tum ref.txt est.txt --delta 1 --delta_unit f
evo_ape tum ref.txt est.txt --align
```

| [评估方式](https://github.com/MichaelGrupp/evo/wiki/Metrics) | 预期 rmse | 原因 |
| --- | ---: | --- |
| 绝对位姿误差（APE） | 2 米 | 同一时刻的两个位置始终相距 2 米。 |
| 相对位姿误差（RPE），间隔 1 帧 | 0 米 | 两条轨迹在相邻帧之间的位移完全相同。 |
| 刚体对齐后的 APE | 约 0 米 | 对齐消除了整条轨迹的固定偏移。 |

再把 `est.txt` 最后一行的 y 坐标从 1 改成 2，只重跑第二条命令。两步的位移误差分别为 0 米和 1 米，RPE 的均方根应约为 0.707 米。比较实际定位算法时，记录所用的帧间隔和对齐方式。如果关心地图中的绝对位置，保留对齐前的结果。

<a id="nav2-grid-row-order"></a>

## 同一张地图，为什么墙在离线预览里跑到了另一边？

用地图图片核对 ROS 2 的 `/map` 消息时，先找一个上下不对称的角落。Nav2 的[测试地图](https://github.com/ros-navigation/navigation2/blob/7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/test/testmap.pgm)左上角是障碍物，左下角是空地。如果直接按文件顺序读，第一格就会判错。

[PGM 文件](https://netpbm.sourceforge.net/doc/pgm.html)从上往下存放各行。[OccupancyGrid.data](https://github.com/ros2/common_interfaces/blob/a941f14bb318d8d904505ed935ccbb97f24a70a4/nav_msgs/msg/OccupancyGrid.msg#L7-L13) 从格子 `(0, 0)` 开始，先沿 x 方向排列。[栅格原点](https://github.com/ros2/common_interfaces/blob/a941f14bb318d8d904505ed935ccbb97f24a70a4/nav_msgs/msg/MapMetaData.msg#L15-L17)在这个格子的左下角。Nav2 Jazzy [读图时倒转行序](https://github.com/ros-navigation/navigation2/blob/7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/src/map_io.cpp#L328-L331)，每行内部仍从左到右。

下面用 Python 标准库联网读取 10 × 10 的 PGM 和[上游测试的预期数组](https://github.com/ros-navigation/navigation2/blob/7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/test/test_constants.cpp#L40-L58)。参照 [Nav2 的逐格断言](https://github.com/ros-navigation/navigation2/blob/7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/test/unit/test_map_io.cpp#L100-L125)，先按图片行序，再按相反行序，分别打印第一格的值和整张图中不符的格数。

```python
from urllib.request import urlopen

base = (
    "https://raw.githubusercontent.com/ros-navigation/navigation2/"
    "7d8a187fe539ee978d87b5462b31fd50cca1b879/nav2_map_server/test/"
)
with urlopen(base + "testmap.pgm", timeout=15) as f:
    magic, size, maximum, pixels = f.read().split(b"\n", 3)
with urlopen(base + "test_constants.cpp", timeout=15) as f:
    table = f.read().decode().split("g_valid_image_content[] = {")[1].split("}")[0]

width, height = map(int, size.split())
assert magic == b"P5" and maximum == b"255" and set(pixels) == {0, 254}
expected = [int(v) for v in table.split(",") if v.strip()]
assert len(pixels) == len(expected) == width * height

occupancy = {0: 100, 254: 0}
values = [occupancy[pixel] for pixel in pixels]
rows = [values[i : i + width] for i in range(0, len(values), width)]
for order in (rows, rows[::-1]):
    grid = [value for row in order for value in row]
    print(grid[0], sum(a != b for a, b in zip(grid, expected)))
```

第一次输出 `100 26`，把第一格误判为占用，整张图有 26 格不符。第二次输出 `0 0`，第一格为空闲，100 格全部吻合。

图片左上角为 `(u, v) = (0, 0)`，列号 `u` 向右递增，行号 `v` 向下递增。要找某个像素在消息中的占用值，查 `data[(height - 1 - v) * width + u]`。已有栅格坐标 `(x, y)` 时，查 `data[y * width + x]`，无需再次翻转。这里的文件头和灰度映射仅适用于这张测试图，未运行 ROS 2 或 Nav2。

<a id="grid-path-cost"></a>

## 小车多走两步，为什么能提前到达？

小车从 `(0, 0)` 走到 `(4, 0)`，只能沿[两行五列的栅格](https://networkx.org/documentation/stable/reference/generated/networkx.generators.lattice.grid_2d_graph.html)上下左右移动。普通路段每步耗时 1 秒。`(2, 0)` 和 `(3, 0)` 之间有一道门，双向通行都要花 5 秒，包含等待时间。绕到另一行可以避开这道门。

在 Python 3.12 虚拟环境中运行 `python -m pip install networkx==3.7`（[版本说明](https://pypi.org/project/networkx/3.7/)）。下面用 [shortest_path](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.generic.shortest_path.html) 找步数最少的路线，用 [A*](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.astar.astar_path.html) 按通行时间选路，再用 [path_weight](https://networkx.org/documentation/stable/reference/generated/networkx.classes.function.path_weight.html) 核算两条路线的耗时。

```python
import networkx as nx

grid = nx.grid_2d_graph(5, 2)
start, goal = (0, 0), (4, 0)
nx.set_edge_attributes(grid, 1, "seconds")
grid[(2, 0)][(3, 0)]["seconds"] = 5

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

fewest = nx.shortest_path(grid, start, goal)
fastest = nx.astar_path(grid, start, goal, heuristic=manhattan, weight="seconds")
for path in (fewest, fastest):
    print(len(path) - 1, "steps,", nx.path_weight(grid, path, "seconds"), "seconds")
```

直行输出 `4 steps, 8 seconds`，其中三步各用 1 秒，过门用 5 秒。绕行输出 `6 steps, 6 seconds`。这里每步至少用 1 秒，所以用横纵坐标差的绝对值之和（曼哈顿距离）估计剩余秒数不会高估。

把过门时间从 5 改成 2，再运行一次，两行都应输出 `4 steps, 5 seconds`。改成 3 时，两条路线都用 6 秒，A* 可能返回任意一条。这个例子只比较静态栅格上的通行时间，未计入转弯耗时或车身尺寸。

<a id="turning-footprint"></a>

## 小车转到一半还没碰墙，能继续转完 90° 吗？

一辆长 0.80 米、宽 0.40 米的矩形小车停在宽 0.85 米的直通道中央。车头起初沿通道的 x 轴正向，车身绕中心逆时针转动。先检查起点、45° 和终点，再补查 60°。

在 Python 3.11+ 虚拟环境中运行 `python -m pip install shapely==2.2.0`（[安装包](https://pypi.org/project/shapely/2.2.0/)）。用 [box](https://shapely.readthedocs.io/en/stable/reference/shapely.box.html) 画出车身和两侧墙体。[rotate](https://shapely.readthedocs.io/en/stable/manual.html#shapely.affinity.rotate) 默认以度为单位，[intersects](https://shapely.readthedocs.io/en/stable/reference/shapely.intersects.html) 在边界刚好接触时也返回真。

```python
from shapely import box, intersects
from shapely.affinity import rotate

body = box(-0.40, -0.20, 0.40, 0.20)
half_gap = 0.85 / 2
walls = [box(-1, -1, 1, -half_gap), box(-1, half_gap, 1, 1)]

for angle in (0, 45, 90, 60):
    pose = rotate(body, angle, origin=(0, 0))
    _, ymin, _, ymax = pose.bounds
    hit = any(intersects(pose, wall) for wall in walls)
    print(angle, f"{ymax - ymin:.3f} m", hit)
```

从[边界坐标](https://shapely.readthedocs.io/en/stable/reference/shapely.bounds.html)取出最大和最小 y 坐标，相减得到车身在通道横向的跨度。前三次分别为 0.400、0.849 和 0.800 米，都输出 `False`。但 60° 时跨度达到 0.893 米，输出 `True`。仅检查起点、中点和终点会漏掉这次碰撞。

转到约 63.4° 时，车身的一条对角线垂直于墙，横向跨度达到最大值，等于对角线长度 `√(0.80² + 0.40²) ≈ 0.8944` 米。把通道宽度改成 0.90 米再运行，四次都应输出 `False`。

练习只考虑居中旋转的矩形，未模拟定位误差或实车运动。要了解导航系统如何描述车身，可继续看 [Nav2 的机器人轮廓指南](https://docs.nav2.org/jazzy/configuration_and_development/first_time_robot_setup_guide/footprint/setup_footprint/)。

<a id="differential-wheel-limits"></a>

## 差速小车限速后，为什么转弯半径变大了？

一辆轮距 0.50 米的差速小车要以 1 米/秒前进，同时以 2 弧度/秒左转。两轮中点的目标转弯半径是 `1 / 2 = 0.50` 米。按 [WPILib 的换算公式](https://github.com/wpilibsuite/allwpilib/blob/v2026.2.2/wpimath/src/main/native/include/frc/kinematics/DifferentialDriveKinematics.h#L52-L69)，左、右轮分别需要 0.50 和 1.50 米/秒。如果每个轮子最多只能跑 1 米/秒，只给右轮减速会怎样？

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install robotpy-wpimath==2026.2.2`（[安装包](https://pypi.org/project/robotpy-wpimath/2026.2.2/)）。用 [DifferentialDriveKinematics](https://robotpy.readthedocs.io/projects/robotpy/en/2026.2.2/wpimath.kinematics/DifferentialDriveKinematics.html) 在底盘速度与轮速之间换算，比较逐轮截断和按比例缩放。[desaturate](https://robotpy.readthedocs.io/projects/robotpy/en/2026.2.2/wpimath.kinematics/DifferentialDriveWheelSpeeds.html) 会直接修改原对象，所以先打印原始轮速。

```python
from wpimath.kinematics import (
    ChassisSpeeds,
    DifferentialDriveKinematics,
    DifferentialDriveWheelSpeeds,
)

drive = DifferentialDriveKinematics(0.50)
wheels = drive.toWheelSpeeds(ChassisSpeeds(1.0, 0.0, 2.0))
limit = 1.0

def clip(speed):
    return min(limit, max(-limit, speed))

def show(label, speeds):
    body = drive.toChassisSpeeds(speeds)
    if body.omega:
        turn = f"radius={abs(body.vx / body.omega):.2f} m"
    else:
        turn = "straight" if body.vx else "stopped"
    print(label, f"left={speeds.left:.2f} right={speeds.right:.2f}", turn)

show("target", wheels)
show("clipped", DifferentialDriveWheelSpeeds(clip(wheels.left), clip(wheels.right)))
wheels.desaturate(limit)
show("scaled", wheels)
```

逐轮截断后，左右轮速分别为 0.50 和 1.00 米/秒，前进速度降至 0.75 米/秒，角速度却减半至 1 弧度/秒，转弯半径增至 0.75 米。按比例缩放时，两轮速度都乘以 2/3，前进速度和角速度也都乘以 2/3，因此仍沿半径 0.50 米的圆弧行驶，走完同一段弧需要更长时间。

把 `limit` 改为 `0.5` 再运行。逐轮截断会让两轮同速，小车改为直行（`straight`），按比例缩放仍保留原来的转弯半径。练习只计算理想运动学，未考虑打滑或电机加速过程。

<a id="pid-wheel-speed-limits"></a>

## 目标轮速已经归零，为什么驱动指令还保持在最大值？

假设驱动器只接受 0 到 1 的正向指令。每隔 0.25 秒读一次轮速，连续 10 次都读到 1 转/秒。前 8 次目标为 2 转/秒，后 2 次降为 0。两组试验都在驱动端限制指令，第二组还给控制器设置相同的 `output_limits`。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install simple-pid==2.0.1`（[安装包](https://pypi.org/project/simple-pid/2.0.1/)）。用固定的 `dt` 离线回放这组读数，关闭微分项，只观察比例项 P、积分项 I 和驱动指令。

```python
from simple_pid import PID

for limits in ((None, None), (0, 1)):
    pid = PID(Kp=0.5, Ki=1, Kd=0, sample_time=None, output_limits=limits)
    for step, target in enumerate([2.0] * 8 + [0.0] * 2, start=1):
        pid.setpoint = target
        command = pid(1.0, dt=0.25)
        drive = min(1.0, max(0.0, command))
        if step >= 8:
            p, i, _ = pid.components
            print(limits, step, f"P={p:.2f} I={i:.2f} drive={drive:.2f}")
```

第 8 次，两组的 `drive` 都是 1，但第一组的积分项已累积到 2。目标归零后，比例项变成 −0.5，积分项每次减少 0.25。第一组的积分项仍有 1.75 和 1.50，所以连续两次输出最大指令。第二组的积分项从 1 开始回落，驱动指令依次降到 0.25 和 0。

查看 [simple-pid 的计算过程](https://github.com/m-lundberg/simple-pid/blob/v2.0.1/simple_pid/pid.py#L125-L153)，`output_limits` 同时限制积分项和最终输出。排查积分饱和时，可把 [`pid.components`](https://github.com/m-lundberg/simple-pid/blob/v2.0.1/simple_pid/pid.py#L175-L181) 和驱动端的指令一起记入日志。练习只比较控制器输出，没有模拟电机响应，无法据此推算停车时间。

<a id="py-trees-selector"></a>

## 拍照的优先级更高，为什么机器人还在巡逻？

假设机器人在巡逻时收到拍照请求。把拍照放在行为树选择器（`Selector`）的第一个分支，巡逻放在第二个分支。每调用一次 `tick_once()` 就让树做一次决策。第一轮没有请求，第二轮把请求设为真，观察选择器有没有再次检查拍照分支。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install py_trees==2.6.1`（[安装包](https://pypi.org/project/py-trees/2.6.1/)）。示例只模拟任务状态，无需 ROS 或相机。

```python
import py_trees as pt
from py_trees.common import Status


class Photo(pt.behaviour.Behaviour):
    def __init__(self):
        super().__init__("photo")
        self.requested = False
        self.checks = 0

    def update(self):
        self.checks += 1
        return Status.RUNNING if self.requested else Status.FAILURE


for memory in (True, False):
    photo = Photo()
    patrol = pt.behaviours.Running("patrol")
    root = pt.composites.Selector("task", memory=memory, children=[photo, patrol])
    for requested in (False, True):
        photo.requested = requested
        root.tick_once()
        print(memory, requested, root.status.name, root.current_child.name,
              photo.checks, patrol.status.name)
```

两棵树第一轮都选中 `patrol`，拍照检查次数为 1。第二轮根节点仍然都显示 `RUNNING`，要看后面三列才能区分发生了什么。

| 选择器设置 | 当前分支 | 累计拍照检查次数 | 巡逻状态 |
| --- | --- | ---: | --- |
| `memory=True` | `patrol` | 1 | `RUNNING` |
| `memory=False` | `photo` | 2 | `INVALID` |

如果需要每轮检查拍照请求，使用 `memory=False`，选择器会从第一个分支重新检查。使用 `memory=True` 时，选择器从上一轮仍在运行的分支继续，跳过排在它前面的分支。参见[选择器实现](https://github.com/splintered-reality/py_trees/blob/acf3c2458b70977697ae4f66d94b35b9208af80d/py_trees/composites.py#L404-L430)。

把请求序列改成 `(False, True, False)` 再试，观察关闭记忆后第三轮如何切回巡逻。表中巡逻分支从 `RUNNING` 变为 `INVALID` 表示它被中断。接入异步任务时，还要在 [`terminate()`](https://github.com/splintered-reality/py_trees/blob/acf3c2458b70977697ae4f66d94b35b9208af80d/py_trees/behaviour.py#L162-L192) 中处理取消和清理。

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

<a id="rosbags-offline"></a>

### 没有安装 ROS，怎样读取录包中的文本？

将上一步生成的整个 `chatter-demo` 目录复制到分析用的电脑。在 Python 3.10+ 虚拟环境中运行 `python -m pip install rosbags==0.11.11`（[版本说明](https://pypi.org/project/rosbags/0.11.11/)）。把下面的代码保存为与 `chatter-demo` 同级的 `read_chatter.py`，在脚本所在目录运行 `python read_chatter.py`。

```python
from pathlib import Path

from rosbags.highlevel import AnyReader

with AnyReader([Path("chatter-demo")]) as reader:
    connections = [
        c
        for c in reader.connections
        if c.topic == "/chatter" and c.msgtype == "std_msgs/msg/String"
    ]
    if not connections:
        raise SystemExit("No /chatter topic of type std_msgs/msg/String")
    count = 0
    for connection, _, raw in reader.messages(connections=connections):
        if count == 0:
            print("First message:", reader.deserialize(raw, connection.msgtype).data)
        count += 1
    print("Messages:", count)
```

核对第一条消息是否为 talker 发布的文本，并将 `Messages` 与 `ros2 bag info` 中 `/chatter` 的条数比较。若只有计数且为 0，说明找到了话题，但没有读到消息。示例使用带消息定义的 MCAP 录包，旧录包缺少定义时请参阅 [AnyReader 的类型配置](https://ternaris.gitlab.io/rosbags/topics/highlevel.html)。

<a id="ros2-callback-tracing"></a>

## 无硬件练习 ROS 2 回调跟踪

在 Linux 上准备 ROS 2 Jazzy、`ros-jazzy-demo-nodes-cpp`、`ros-jazzy-ros2trace` 和 `babeltrace`。每个终端加载同一套 Jazzy 环境并使用同一个测试用 ROS 域。

1. 运行 `ros2 run tracetools status`，确认显示 `Tracing enabled`。在第一终端运行 `ros2 trace --session-name chatter-trace --list`，按提示启动跟踪。先启动跟踪，再启动节点，以便记录节点和订阅初始化事件。
2. 在另外两个终端分别运行 `ros2 run demo_nodes_cpp talker` 和 `ros2 run demo_nodes_cpp listener`。等 listener 收到几条消息后停止节点，再回到第一终端按提示结束跟踪。
3. 运行 `babeltrace ~/.ros/tracing/chatter-trace`，检查事件中是否有 `ros2:callback_start` 和 `ros2:callback_end`。如需统计回调耗时，安装 `ros-jazzy-tracetools-analysis`，按 [Jazzy 官方教程](https://docs.ros.org/en/jazzy/Tutorials/Advanced/ROS2-Tracing-Trace-and-Analyze.html)查看 [Jazzy 回调耗时笔记本](https://github.com/ros-tracing/tracetools_analysis/blob/jazzy/tracetools_analysis/analysis/callback_duration.ipynb)，把数据路径改为本次跟踪目录。

如果要比较两套计算平台或 ROS 2 配置，可从 [RobotPerf 基准目录](https://github.com/robotperf/benchmarks/tree/main/benchmarks)选择与任务相近的负载，并先核对该基准的依赖。比较时使用相同的输入和测量方式，记录硬件、软件版本和配置，方便复现结果。

回调耗时反映单次回调从开始到结束的时间。排查从发布到接收的延迟时，还需要对照消息传输和执行器调度事件。

<a id="esp32-partitions"></a>

## 给 ESP32 传感器配置多留 4 KiB，应用分区会移动多少？

假设传感器节点用非易失性存储（NVS）保存配置。要把容量从 28 KiB 增至 32 KiB，可以先用 ESP-IDF 的[分区表工具](https://docs.espressif.com/projects/esp-idf/zh_CN/v6.1.1/esp32/api-guides/partition-tables.html)检查后面应用程序的位置。这个练习只处理本地文件，无需开发板。

在空目录中保存乐鑫 [ESP-IDF v6.1.1 的 `gen_esp32part.py`](https://github.com/espressif/esp-idf/blob/v6.1.1/components/partition_table/gen_esp32part.py) 源文件。将下面的内容保存为 `layout.csv`，留空两个 `Offset` 字段，让工具计算起始地址。

```csv
# Name, Type, SubType, Offset, Size
nvs, data, nvs, , 28K
factory, app, factory, , 1M
```

用 Python 3.12 生成二进制分区表，再把它读回为文本。

```bash
python gen_esp32part.py layout.csv layout.bin
python gen_esp32part.py layout.bin
```

第一次输出中，`nvs` 从 `0x9000` 开始，`factory` 从 `0x10000` 开始。把 `28K` 改为 `32K`，重跑两条命令。此时 NVS 后的第一个空闲地址是 `0x11000`，而应用分区必须按 64 KiB 对齐，所以 `factory` 移到 `0x20000`，比原来后移了 64 KiB。

保留 `32K`，把最后一行改成 `factory, app, factory, 0x10000, 1M`，只运行第一条命令。工具应报告 `Partitions overlap`，因为固定的应用起点落在扩容后的 NVS 内。该示例只检查分区布局，未验证固件大小或设备启动。

<a id="opencat-board"></a>

## OpenCat 解压后，Arduino 为什么找不到 `src/OpenCat.h`？

原版 Bittle 使用 NyBoard，Bittle X 使用 BiBoard。如果换过主板，按实际安装的主板选择仓库，下载完整源码。

| 主板和芯片 | 下载源码 | 目录改名后的主文件路径 | Petoi 配置指南 |
| --- | --- | --- | --- |
| NyBoard（ATmega328P） | [OpenCat](https://github.com/PetoiCamp/OpenCat-Quadruped-Robot) | [`OpenCat/OpenCat.ino`](https://github.com/PetoiCamp/OpenCat-Quadruped-Robot/blob/f4283c6bf7f8d2c0d8b50e1c434a334904f8db94/OpenCat.ino#L46-L84) | [NyBoard](https://guide.petoi.com/arduino-ide/upload-sketch-for-nyboard) |
| BiBoard（ESP32） | [OpenCatEsp32](https://github.com/PetoiCamp/OpenCatEsp32-Quadruped-Robot) | [`OpenCatEsp32/OpenCatEsp32.ino`](https://github.com/PetoiCamp/OpenCatEsp32-Quadruped-Robot/blob/6f7c22678fc3d5493ebe11e853538b75c84e38ce/OpenCatEsp32.ino#L1-L30) | [BiBoard](https://guide.petoi.com/arduino-ide/upload-sketch-for-biboard) |

[Arduino 要求](https://docs.arduino.cc/arduino-cli/sketch-specification/)工程目录与主文件去掉 `.ino` 后的名字一致。例如，解压后若看到 `OpenCatEsp32-Quadruped-Robot-main`，只删掉 `-main` 还会多出 `-Quadruped-Robot`。打开 IDE 前，将含有 `OpenCatEsp32.ino` 和 `src` 的整个目录改名为 `OpenCatEsp32`。

两个主文件都用 `#include "src/OpenCat.h"`。如果 IDE 已经把 `.ino` 单独移入新目录，先重新解压并按上表改名。打开主文件前，确认同级有 `src` 文件夹，里面有 `OpenCat.h`。

选好主板后还要核对机型。上表链接的两份主文件都默认启用 `BITTLE`，而 `NYBBLE` 被注释掉了。以 Nybble Q 为例，选用 BiBoard 工程后，按指南确认启用的是 `NYBBLE`，再核对主板版本。

<a id="serial-encoder-lines"></a>

## 轮子一直正转，为什么串口读到的累计计数突然变小？

假设底盘每次发一行十进制编码器计数，用换行符 `\n` 结束。三次计数依次是 1234、1250、1266，每次增加 16。试着只改接收端每次读取的字节数，看能否还原这两个增量。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install pyserial==3.5`（[安装包](https://pypi.org/project/pyserial/3.5/)）。用 [`loop://` 回环](https://pyserial.readthedocs.io/en/latest/url_handlers.html#loop)把写入的数据送回接收端。设置 `timeout=0` 后，[`read(size)`](https://pyserial.readthedocs.io/en/latest/pyserial_api.html#serial.Serial.read) 立即返回当前能读到的至多 `size` 个字节，可能在数字中间截断。

```python
import serial


def compare(size):
    chunks, by_chunk, by_line = [], [], []
    pending = b""
    with serial.serial_for_url("loop://", timeout=0) as port:
        port.write(b"1234\n1250\n1266\n")
        while chunk := port.read(size):
            chunks.append(chunk)
            by_chunk.extend(int(x) for x in chunk.splitlines() if x)
            *lines, pending = (pending + chunk).split(b"\n")
            by_line.extend(int(x) for x in lines)
    assert not pending and by_line == [1234, 1250, 1266]
    print(size, chunks, by_chunk, by_line)


compare(5)
compare(8)
```

| 每次最多读取 | 每块单独转整数 `by_chunk` | 拼好整行再转整数 `by_line` |
| --- | --- | --- |
| 5 字节 | 1234、1250、1266 | 1234、1250、1266 |
| 8 字节 | 1234、125、0、1266 | 1234、1250、1266 |

5 字节恰好是一整行，掩盖了解析问题。改成 8 字节后，第一块以 `125` 结尾，第二块以 `0\n` 开头。把两块分别解析就会多出一次读数。把最后一个换行符之后的字节保存在 `pending` 里，等下一块到达后拼回去，才能读到 1250。再试 `compare(1)`，观察整行解析的断言是否仍能通过。

本例预先写入全部数据。实际连续采集时，接收缓冲区暂时为空也要保留半行，等后续字节到达。这里只处理以换行符结尾的合成数字，接入设备时还需按协议限制行长并处理无效数据。

<a id="pms7003-fields"></a>

## 同一帧 PMS7003 数据里，为什么有两个 PM2.5 读数？

树莓派环境监测站的[传感器驱动](https://github.com/automaticdai/rpi-environmental-sensing/blob/b394add1c3bc09677a92877e792dcbc20729e97a/pms7003.py#L20-L35)把两项读数分别命名为 `pm2_5` 和 `pm2_5_atm`。按[攀藤 PMS7003 手册附录一（PDF 镜像，第 13–14 页）](https://aqicn.org/air/sensor/spec/pms7003-english-v2.5.pdf#page=13)，Data 2 是标准颗粒物浓度（CF=1），Data 5 是大气环境下的浓度。两者的单位都是 µg/m³。

用 Python 3 标准库读取一帧合成数据。帧头为 `42 4D`，接着的 `00 1C` 表示后面还有 28 字节。末尾两字节保存前 30 字节的累加和。

```python
def pm25(frame):
    if len(frame) != 32 or frame[:4] != bytes.fromhex("42 4D 00 1C"):
        raise ValueError("Expected one PMS7003 frame")
    if sum(frame[:-2]) != int.from_bytes(frame[-2:], "big"):
        raise ValueError("Checksum mismatch")
    return {
        "pm2_5": int.from_bytes(frame[6:8], "big"),
        "pm2_5_atm": int.from_bytes(frame[12:14], "big"),
    }

frame = bytes.fromhex(
    "42 4D 00 1C 00 12 00 26 00 33 00 0D 00 1E 00 28 "
    "04 B0 03 52 01 C2 00 8C 00 0A 00 01 97 00 04 63"
)
print(pm25(frame))
```

输出为 `{'pm2_5': 38, 'pm2_5_atm': 30}`。上游[主程序](https://github.com/automaticdai/rpi-environmental-sensing/blob/b394add1c3bc09677a92877e792dcbc20729e97a/main.py#L165-L210)选取 `pm2_5` 写入日志，并在启用 MQTT 时发布到 `<sensor_name>/PM2_5`。如果仪表盘从同一帧选取 `pm2_5_atm`，就会显示 30。比较两套记录前先核对字段和采样时刻。再把示例中的 `26` 改成 `27`，保留原来的校验和，观察程序怎样拒绝这帧数据。

<a id="can-standard-id-filter"></a>

## 过滤器只填了 0x181，为什么还会收到 0x1181？

假设关节驱动器用标准帧 `0x181` 上报电流，另一台设备用扩展帧 `0x1181` 上报状态。先检查日志程序选中了哪些帧，再按 [DBC 定义解码电流](#can-signed-current)。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install python-can==4.7.0`（[安装包](https://pypi.org/project/python-can/4.7.0/)）。让[虚拟总线](https://python-can.readthedocs.io/en/stable/interfaces/virtual.html)接收自己发送的三帧合成报文。每次只改接收过滤器，保留标准帧 `0x182` 作为对照。

```python
import can

frames = [(0x182, False), (0x1181, True), (0x181, False)]
rule = {"can_id": 0x181, "can_mask": 0x7FF}
for filters in ([rule], [{**rule, "extended": False}]):
    with can.Bus(
        interface="virtual", channel="joint-test",
        receive_own_messages=True, ignore_config=True,
    ) as bus:
        bus.set_filters(filters)
        for frame_id, extended in frames:
            bus.send(can.Message(arbitration_id=frame_id, is_extended_id=extended))
        received = []
        while (msg := bus.recv(timeout=0.1)) is not None:
            received.append((hex(msg.arbitration_id), msg.is_extended_id))
        print(received)
```

第一次输出 `[('0x1181', True), ('0x181', False)]`。按 [set_filters 的匹配规则](https://python-can.readthedocs.io/en/stable/bus.html#can.BusABC.set_filters)，掩码 `0x7FF` 只比较低 11 位，`0x1181 & 0x7FF` 也等于 `0x181`。第二次加上 `"extended": False`，只剩 `[('0x181', False)]`。两次都排除了 `0x182`。

实际记录时，把 [`is_extended_id`](https://python-can.readthedocs.io/en/stable/message.html#can.Message.is_extended_id) 和完整 ID 一起保存，便于区分帧格式。练习只验证软件过滤规则，未测试硬件过滤器或总线仲裁。

<a id="can-signed-current"></a>

## 为什么会把 −1.25 A 的关节电流读成 654.11 A？

假设关节驱动器的两条参考记录分别为 +1.25 A 和 −1.25 A。对应的 CAN 帧 ID 都是 `0x181`（十进制 385），数据分别为 `7D 00` 和 `83 FF`。如果只拿第一条记录核对解码程序，可能看不出符号配置有误。

在 Python 3.12 或 3.14 虚拟环境中运行 `python -m pip install cantools==46.0.0`（[安装包](https://pypi.org/project/cantools/46.0.0/)）。下面的代码用两份 DBC 信号定义解码同一组数据。按 [cantools 的 DBC 解析规则](https://github.com/cantools/cantools/blob/eea4d5588f2f011cda040f77b0f7c069de8047df/src/cantools/database/can/formats/dbc/dbc_loader.py#L1030-L1042)，`0|16` 表示从第 0 位开始取 16 位，`@1-` 表示小端有符号整数，`@1+` 表示小端无符号整数。

```python
import cantools

for sign, limits in [("-", "-327.68|327.67"), ("+", "0|655.35")]:
    dbc = f"""
VERSION ""
NS_ :
BS_:
BU_: Drive Logger

BO_ 385 JointStatus: 2 Drive
 SG_ Current : 0|16@1{sign} (0.01,0) [{limits}] "A" Logger
"""
    db = cantools.database.load_string(dbc, database_format="dbc")
    for sample in ("7D 00", "83 FF"):
        data = bytes.fromhex(sample)
        raw = db.decode_message(0x181, data, scaling=False)["Current"]
        amps = db.decode_message(0x181, data)["Current"]
        print(f"@1{sign}  {sample}  raw={raw}  {amps:.2f} A")
```

用 [`scaling=False`](https://github.com/cantools/cantools/blob/eea4d5588f2f011cda040f77b0f7c069de8047df/src/cantools/database/can/database.py#L694-L718) 查看原始整数，再按 [`原始值 × 0.01 + 0`](https://github.com/cantools/cantools/blob/eea4d5588f2f011cda040f77b0f7c069de8047df/src/cantools/database/conversion.py#L189-L199) 换算成安培。两种定义都把 `7D 00` 读成 125。对于 `83 FF`，无符号结果是 `0xFF83 = 65411`，而有符号结果是 `65411 − 65536 = −125`。只有后者能还原参考值 −1.25 A。

再把第二条数据换成 `FF FF`。使用 `@1-` 应得到 −0.01 A，使用 `@1+` 则得到 655.35 A。排查实际日志时，请先查设备协议，再用已知正负值各核对一次。本例只读取合成数据，不连接总线或发送报文。

<a id="cube-3d8-bit-order"></a>

## 3D8 光立方两端都能亮，为什么中间的图案沿 z 轴翻转了？

给 [3D8 光立方](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/drvdm_3d8/drvdm_3d8.cpp#L1-L14)生成图案时，先用一个亮点检查位序。驱动把 8 × 8 × 8 个 LED 的开关状态存为 [8 行、每行 64 位](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/dotmatrix/dot-matrix-3d8.h#L66-L67)，共 64 字节。固定 `x` 和 `y` 后，沿 z 轴的 8 个点共用一个字节。三个坐标都从 0 数到 7。

作者的 [`setDot`](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/dotmatrix/dot-matrix-3d8.cpp#L26-L38) 把三维坐标转换成第 `y` 行、第 `8 * x + z` 列。每行 8 字节，因此[字节下标](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/dotmatrix/dot-matrix.cpp#L139-L143)是 `8 * y + x`。写入时，[列号的低三位](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/dotmatrix/dot-matrix.cpp#L51-L56)决定从[最高位](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/common/bit_op.h#L16-L19)向右移动几位。

用 Python 3 比较两种位序。下例固定 `x = 2`、`y = 3`，先同时点亮两端，再单独点亮 `z = 1`。

```python
def make_frame(x, y, points, *, high_first):
    frame = bytearray(64)
    for z in points:
        mask = (0x80 >> z) if high_first else (1 << z)
        frame[8 * y + x] |= mask
    return frame


for points in [(0, 7), (1,)]:
    for high_first in (True, False):
        frame = make_frame(2, 3, points, high_first=high_first)
        print(points, high_first, f"{frame[26]:08b}")
```

同时点亮两端，两种写法都得到 `10000001`。只点亮 `z = 1` 时，作者的位序得到 `01000000`，从低位开始则得到 `00000010`，按作者的位序解读会亮在 `z = 6`。如果缓冲区与预期一致，实物仍有偏差，再核对[示例选用的扫描模式](https://github.com/aguegu/dot-matrix/blob/6b1836b2da8a002de15324eee0dfa5259486e113/drvdm_3d8/examples/AnimationBasic/AnimationBasic.ino#L40-L55)和接线。本例只检查内存中的图案，无需接入控制板。

<a id="gameduino-jpeg"></a>

## Gameduino 2/3 能显示文字，为什么 JPEG 示例没有图片？

从 [Excamera 安装页](https://excamera.com/sphinx/gameduino2/code.html)下载 Arduino 库，在下载目录用 Python 3 运行 `python -m zipfile -l Gameduino2-v1.3.4.zip`。清单里有 `Gameduino2/1.Basics/jpeg/jpeg.ino`，却没有它要读的 `healsky3.jpg`。2027-01-01 核查时，安装页另外提供的素材包 `Gameduino2sd.zip` 返回 HTTP 404。可以直接从作者仓库取得这张图。

1. 在 [Arduino IDE](https://support.arduino.cc/hc/en-us/articles/5145457742236-Install-libraries-in-the-Arduino-IDE) 中选择 `Sketch → Include Library → Add .ZIP Library`，导入下载的库。按[官方 FAQ](https://excamera.com/sphinx/gameduino2/faq.html)，无需插卡就能用 `1.Basics/helloworld` 检查文字显示，用 `3.Peripherals/sketch` 测试触摸绘图。
2. 打开作者仓库里的 [healsky3.jpg](https://github.com/jamesbowman/gd2-lib/blob/90c2e99728a6eea197f4ea14ff70765694ca5245/sdcard/healsky3.jpg)，下载原始文件（128 × 128 像素）。保留文件名，直接放在 microSD 卡根目录。仓库中的 `sdcard` 是素材目录，[读卡代码](https://github.com/jamesbowman/gd2-lib/blob/90c2e99728a6eea197f4ea14ff70765694ca5245/GD2.h#L761-L776)仅在卡的根目录查找文件。
3. 插卡后再试 [`1.Basics/jpeg`](https://github.com/jamesbowman/gd2-lib/blob/90c2e99728a6eea197f4ea14ff70765694ca5245/examples/jpeg.ino#L5-L11)。如果原图能显示，换自己的图片后失败，按[作者说明](https://github.com/jamesbowman/gd2-lib/blob/90c2e99728a6eea197f4ea14ff70765694ca5245/README.md#L88-L96)检查文件名是否符合 8.3 格式（主文件名最多 8 个字符，扩展名最多 3 个字符）、图片是否保存为基线式 JPEG。换了文件名也要同步修改 `GD.load()` 的参数。

<a id="robopeak-pixel-shift"></a>

## 光斑中心偏一个像素，测距结果会变多少？

RoboPeak 3D 扫描仪的 Windows 客户端会在图像的每一行[寻找亮度峰值](https://github.com/robopeak/rp-3d-scanner/blob/627fcfaa3b734902b87072655bd428b867bb3edb/pc-client/3d-scanner-win32/src/applet/bridge_extension/3dscanner/pc-client/win32/src/main.cpp#L89-L130)。峰值达到阈值后，程序取峰值所在像素和左右各 10 个像素，按亮度计算加权平均横坐标 `x`。因此光斑中心可以落在两个像素之间。

用 Python 3 对比三个合成坐标。这里只复算 [`calcDistanceByPos` 中的 `center_distance`](https://github.com/robopeak/rp-3d-scanner/blob/627fcfaa3b734902b87072655bd428b867bb3edb/pc-client/3d-scanner-win32/src/applet/bridge_extension/3dscanner/pc-client/win32/src/main.cpp#L183-L215)。第 199 行实际计算时没有加上函数开头注释中的常数 `d`。

```python
def center_distance(x):
    return 698.1 / (4.354 - 0.006912 * x)


for x in (300, 500, 600):
    for shift in (1, 0.1):
        change = center_distance(x + shift) / center_distance(x) - 1
        print(x, shift, f"{change:.2%}")
```

向右偏 1 像素时，三个位置的计算值分别增加 0.30%、0.78% 和 3.46%。同样偏移 0.1 像素时，增幅分别为 0.03%、0.08% 和 0.34%。在这三个位置中，`x` 越大，分母越小，同样的像素偏移引起的相对变化越大。

客户端还会结合俯仰角和旋转半径计算最终距离。这组数值只反映原项目标定参数下中间量的变化，不能当作扫描仪的实测精度。换相机后需重新标定。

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
