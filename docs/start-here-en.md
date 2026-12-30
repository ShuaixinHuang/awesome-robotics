# Awesome Robotics quick guide

Explore a Chinese-language catalog of robotics and embodied AI resources, with links to upstream code, documentation, models, and datasets.

| If you want to… | Start with |
| --- | --- |
| Explore simulation without robot hardware | [Rotate a single link in MuJoCo (Chinese)](learning-paths.md#mujoco-site-positions) to update the tip position and save a snapshot without a viewer. Then try a [Menagerie model](https://github.com/google-deepmind/mujoco_menagerie) or browse [simulation and datasets](../README.md#simulation). |
| Generate a URDF from one parameter | Use [Xacro](https://github.com/ros/xacro/wiki) to [change the spacing between two camera mounts (Chinese)](learning-paths.md#xacro-mounts) and check both joint origins without ROS. |
| Collect data for a robot arm | Follow the [LeRobot documentation](https://huggingface.co/docs/lerobot) and replay a recorded episode before training. |
| Check a sensor-to-base transform | Use [SciPy RigidTransform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.RigidTransform.html) and a [known point (Chinese)](learning-paths.md#sensor-transform) to catch a quaternion ordering mistake that a round trip can miss. |
| Diagnose a depth error with a square marker | Detect an [ArUco marker](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html) in a synthetic image and [vary its assumed size (Chinese)](learning-paths.md#aruco-marker-scale) to see why the corners can line up even when the depth is wrong. |
| Troubleshoot missing right images on a MYNT EYE camera | [Match the ROS 1 driver to your camera (Chinese)](learning-paths.md#mynt-eye-stereo) and compare the Depth SDK’s C++ and ROS defaults for `stream_mode`. |
| Try a vision-language-action policy | Run the upstream [OpenPI inference example](https://github.com/Physical-Intelligence/openpi#readme) and browse [other VLA projects](../README.md#vla). |
| Build an application with ROS 2 | Start with the [MoveIt 2 tutorials](https://moveit.picknik.ai/main/index.html) and browse [manipulation resources](../README.md#manipulation). |
| Compare mobile robot routes | Use [NetworkX](https://github.com/networkx/networkx) to [plan a route on a small grid (Chinese)](learning-paths.md#grid-path-cost) and see when a detour saves time. |
| Diagnose a wider turn after limiting wheel speeds | Use RobotPy WPIMath to [compare clipping and proportional scaling on a differential drive (Chinese)](learning-paths.md#differential-wheel-limits). See when clipping makes the robot go straight. |
| Simulate mobile robot navigation with ROS 2 | Pair Jazzy with Gazebo Harmonic using the [Gazebo installation guide](https://gazebosim.org/docs/latest/ros_installation/), then send a navigation goal in the [Nav2 Jazzy simulation tutorial](https://docs.nav2.org/jazzy/getting_started/index.html). |
| Record and replay ROS 2 messages without hardware | Follow the [record-and-replay walkthrough in Chinese](learning-paths.md#ros2-record-replay) or the [official Jazzy tutorial](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html). Use the [MCAP CLI](https://mcap.dev/guides/cli) to inspect a local recording. |
| Read messages on a computer without ROS | Use [Rosbags](https://ternaris.gitlab.io/rosbags/) to [decode the first message and count the records on `/chatter` (Chinese)](learning-paths.md#rosbags-offline) in Python. |
| Trace ROS 2 callback timing without hardware | Use the [Jazzy tracing walkthrough in Chinese](learning-paths.md#ros2-callback-tracing) to check callback events, then try the [upstream analysis notebook](https://github.com/ros-tracing/tracetools_analysis/blob/jazzy/tracetools_analysis/analysis/callback_duration.ipynb). |
| Study localization and mapping | Browse the [SLAM and perception catalog](../README.md#slam) for visual, inertial, and lidar projects. Compare absolute and relative pose errors with [two synthetic trajectories in evo (Chinese)](learning-paths.md#evo-trajectory). |
| Plan storage for an ESP32 sensor node | Use the [ESP-IDF partition exercise (Chinese)](learning-paths.md#esp32-partitions) to see why adding 4 KiB of configuration space can move an application by 64 KiB. See the [ESP32-DevKitC V4 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) for board pinouts. |
| Diagnose an implausible joint current in CAN logs | [Decode two samples with cantools (Chinese)](learning-paths.md#can-signed-current) to see why checking only positive readings can hide a signedness error in the DBC file. No CAN adapter is needed. |
| Find the open-source RTOS from older TencentOS Tiny tutorials | The project [moved to AtomGit as TobudOS](https://github.com/OpenAtomFoundation/TobudOS). Start with the [kernel](https://atomgit.com/tobudos/kernel) or check [hardware support](https://atomgit.com/tobudos/ChipAdaptation) for your board. |

See the [full catalog](../README.md#navigation), [update history](../CHANGELOG.md), or [suggest a resource or correction](https://github.com/ShuaixinHuang/awesome-robotics/issues/new/choose).
