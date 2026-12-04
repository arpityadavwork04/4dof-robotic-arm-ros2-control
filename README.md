# 4-DOF Robotic Arm Simulation with `ros2_control` (ROS2 Humble)

## 1. Project Overview
A custom 4-Degree-of-Freedom (4-DOF) articulated robotic arm modeled from CAD STL meshes and simulated in Gazebo Classic using `ros2_control` and `JointTrajectoryController`. Includes a custom ROS2 Python trajectory publisher node (`SimpleJointMover`) for automated joint actuation.

## 2. Objectives
- Convert custom 4-DOF arm CAD assemblies (`base`, `link1`–`link4`) into a physics-enabled URDF with inertial properties.
- Configure `gazebo_ros2_control` with position command interfaces and position/velocity state interfaces.
- Control joint trajectories programmatically via ROS2 Python nodes and CLI trajectory messages.

## 3. Technologies Used
- **Middleware:** ROS2 Humble (Ubuntu 22.04)
- **Language:** Python 3 (`rclpy`)
- **Simulation & Visualization:** Gazebo Classic (`gazebo_ros`), RViz2
- **Control:** `ros2_control`, `gazebo_ros2_control`, `joint_state_broadcaster`, `joint_trajectory_controller`

## 4. System Architecture
`SimpleJointMover` (`node.py`) publishes `JointTrajectory` waypoints to `controller_manager` (100 Hz), which drives `arm_controller` (`JointTrajectoryController`) inside Gazebo via `gazebo_ros2_control`.

## 5. Hardware / Simulation Components
- **Links (`meshes/`):** `base`, `link1`, `link2`, `link3`, `link4` (CAD STL meshes scaled `0.001`).
- **Actuated Revolute Joints:** `base_to_link1` (`[-3.14, 3.14] rad`), `link1_to_link2`, `link2_to_link3`, `link3_to_link4`.

## 6. ROS2 Packages
- `arm_control` (`ament_python`): URDF description, CAD STL meshes, `controllers.yaml`, Gazebo launch file, RViz config, and `joint_mover` node.

## 7. Node Communication
- `gazebo.launch.py` processes `my_robot.urdf` via `xacro`, starts `robot_state_publisher`, launches Gazebo, spawns the arm entity, and spawns `joint_state_broadcaster` and `arm_controller`.
- `joint_mover` runs a `4.0 s` periodic timer using `use_sim_time=True` to publish alternating `JointTrajectory` waypoints.

## 8. Topics, Services and Actions
- `/arm_controller/joint_trajectory` (`trajectory_msgs/msg/JointTrajectory`): Command topic accepted by `JointTrajectoryController`.
- `/arm_controller/follow_joint_trajectory` (`control_msgs/action/FollowJointTrajectory`): Action interface for closed-loop trajectory execution.
- `/joint_states` (`sensor_msgs/msg/JointState`): Joint position and velocity feedback published at `100 Hz`.
- `/robot_description` (`std_msgs/msg/String`): Processed URDF XML description.

## 9. TF Frame Structure
`world -> base_link -> link1 -> link2 -> link3 -> link4`

## 10. Sensor Integration
- Uses `ros2_control` joint encoder state interfaces (`position` and `velocity`) across all 4 revolute joints.

## 11. Installation
`sudo apt update && sudo apt install -y ros-humble-gazebo-ros-pkgs ros-humble-gazebo-ros2-control ros-humble-ros2-control ros-humble-ros2-controllers ros-humble-xacro`

## 12. Build Instructions
`mkdir -p ~/arm_ws/src && cd ~/arm_ws/src` -> clone repo -> `cd ~/arm_ws && colcon build --symlink-install && source install/setup.bash`

## 13. Execution Instructions
- `ros2 launch arm_control gazebo.launch.py`
- `ros2 run arm_control joint_mover --ros-args -r /set_joint_trajectory:=/arm_controller/joint_trajectory`

## 14. Screenshots / Demo
Gazebo simulation and RViz2 screenshots can be added to `docs/`.

## 15. Current Status
- **Implemented:** 4-DOF URDF with CAD STL meshes, `ros2_control` `JointTrajectoryController` at `100 Hz`, portable `gazebo.launch.py`, and Python `SimpleJointMover` node.
- **Planned:** Forward/Inverse Kinematics analytical solver node and MoveIt2 motion planning config.

## 16. Future Improvements
- Align the default publisher topic in `node.py` directly to `/arm_controller/joint_trajectory` across all 4 joints.
- Add a parallel-jaw gripper link and controller to `link4`.
