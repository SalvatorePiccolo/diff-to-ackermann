# Differential to Ackermann Command Conversion

A ROS 2 Humble package designed to convert velocity commands from a differential drive vehicle into Ackermann steering commands for the Hunter SE robot.

## Kinematic Assumptions & Edge Cases
As per the physical constraints of an Ackermann steering vehicle, several edge cases are explicitly handled:

1. **Pure Rotation:**

   Unlike differential drive robots, an Ackermann vehicle cannot rotate in place. If a pure rotation command is received ($|v| < \text{deadzone}, |\omega| \ge \text{deadzone}$), the node actively blocks the command, forces velocities to `0.0`, and logs a throttled `[WARN]`.

2. **Physical Steering Limits (Clamping):**

   The steering angle $\delta$ is calculated using the bicycle model approximation: 
   $$\delta = \arctan\left(\frac{L \cdot \omega}{v}\right)$$
   ensuring correct steering direction for forward and reverse motion.
   Based on the Hunter SE URDF, the wheelbase ($L$) is approx. `0.55m`.
   The maximum physical steering angle is constrained to `0.6458 rad` (approx. 37°). The node enforces a mathematical clamp on the output.

3. **Deadzone & Noise Filtering:**

   A deadzone of 0.03 is applied to both linear and angular velocity inputs to filter out low-speed noise and joystick drift.  
   Commands falling within this threshold are treated as a full stop.

## Node Parameters
The node is configurable to allow easy adaptation to other Ackermann vehicles.

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `wheelbase` | `double` | `0.55` | Distance between the front and rear axles (meters). |
| `max_steer` | `double` | `0.6458` | Maximum physical steering angle (radians). |
| `deadzone` | `double` | `0.03` | Velocity threshold (m/s and rad/s). |
| `input_topic` | `string` | `/diff_cmd_vel` | Topic subscribed to for incoming diff-drive commands. |
| `output_topic` | `string` | `/cmd_vel` | Topic published to with Ackermann-ready commands. |

## 📋 Requirements
* **OS:** Ubuntu 22.04
* **ROS 2:** Humble Hawksbill
* **Simulation:** Hunter SE Gazebo Simulator (Clone and build the official repository in your workspace before running).

## Installation & Usage

### 1. Build the Package
```bash
cd ~/ros2_ws
colcon build --packages-select diff_to_ackermann
```

### 2. Launch the Simulation
In a new terminal, launch the Hunter SE Gazebo environment:
```bash
ros2 launch hunter_se_gazebo hunter_se.launch.py
```

### 3. Run the Conversion Node
In a separate terminal, run the node:
```bash
ros2 run diff_to_ackermann conversion_node
```

### 4. Send Velocity Commands
You can drive the robot using either `rqt_robot_steering` or direct CLI publishing.

**Option A: rqt_robot_steering (GUI)**
```bash
ros2 run rqt_robot_steering rqt_robot_steering
```
*Important: Ensure the topic name in the GUI is changed to `/diff_cmd_vel` to route commands through the conversion node.*

**Option B: CLI Publishing**
To test the boundary limits (clamping), publish an extreme command directly:
```bash
ros2 topic pub --once /diff_cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}, angular: {z: 1.0}}"
```

## Testing Strategy
To ensure the reliability of the node, a testing approach was implemented.

### 1. Unit Verification (`colcon test`)
The core logic is verified through tests located in the [test](src/diff_to_ackermann/test/) directory.
* **Kinematics & Boundary Value Analysis (`test_kinematics.py`):** Tests evaluate symmetry (reverse vs. forward steering), steer angle clamping and straight-line consistency.
* **Code Quality (`test_flake8.py`, `test_pep257.py`):** The codebase adheres to PEP 8 formatting and PEP 257 docstring standards, validated via `ament_flake8` and `ament_pep257`.

To run the test suite and see the direct output:
```bash
colcon test --event-handlers console_direct+ --packages-select diff_to_ackermann
```

### 2. Video Validation
Screen recordings demonstrating pure rotation rejection (blocked command), circular driving within kinematic limits, and steering angle clamping are available in the [video](video/) directory.
In the clamped case, the steering angle is saturated at the physical limit (≈ 37.002°).

## Systemd Service
To enable automatic startup of the diff_to_ackermann conversion node at boot time, a systemd service is available in the [Systemd service](src/diff_to_ackermann/systemd/) directory.
The service ensures that the ROS 2 environment is properly sourced and that the node is launched after the network is available.


```
