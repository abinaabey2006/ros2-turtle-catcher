# Autonomous Trajectory Control in ROS 2 Turtlesim 🎯🐢

A multi-node robotics project developed in **ROS 2 Humble** that implements continuous trajectory control to track and intercept dynamically spawned targets within the Turtlesim environment. 

Rather than relying on basic teleoperation, this system uses a mathematical Proportional (P) control loop to calculate Euclidean distance and heading in real-time, issuing precise velocity commands to close the gap autonomously.

## 🚀 Features

* **Asynchronous Service Calls:** Dynamically generates target coordinates and interacts with the `/spawn` service without blocking the main ROS 2 thread.
* **Proportional Control Loop:** Continuously calculates the positional error between the active robot and its target.
* **Trajectory Control:** Utilizes `math.atan2` to compute the exact rotational heading and normalizes angles to ensure the robot always takes the most efficient turning path.
* **Object-Oriented Node Design:** Built using clean, scalable Python classes inheriting from `rclpy.node.Node`.

## ⚙️ System Architecture

The package `turtle_catcher` consists of two primary custom nodes:

1. **`turtle_spawner`**
   * Periodically drops new "target" turtles into the simulation at randomized `(x, y)` coordinates.
   * Broadly publishes these target coordinates via a custom `Pose` topic for the controller to track.
2. **`turtle_controller`**
   * Subscribes to both the main turtle's current pose and the target's broadcasted pose.
   * Executes a control loop at 10Hz to calculate linear and angular velocities.
   * Publishes `geometry_msgs/Twist` commands to actively drive the turtle to the target's exact location.

## 🛠️ Prerequisites

* **OS:** Ubuntu 22.04
* **Middleware:** ROS 2 Humble
* **Language:** Python 3
* **Dependencies:** `rclpy`, `turtlesim`, `geometry_msgs`

## 💻 Installation & Setup

1. **Clone the repository into your ROS 2 workspace:**
   ```bash
   cd ~/your_workspace/src
   git clone [https://github.com/YOUR_USERNAME/ros2-turtle-catcher.git](https://github.com/YOUR_USERNAME/ros2-turtle-catcher.git)

    Build the workspace:
    Bash

    cd ~/your_workspace
    colcon build --packages-select turtle_catcher

    Source the setup file:
    Bash

    source install/setup.bash

🏃‍♂️ Running the Project

To see the trajectory control in action, open three separate terminals, making sure to source your workspace (source install/setup.bash) in each one.

Terminal 1: Launch the simulation environment
Bash

ros2 run turtlesim turtlesim_node

Terminal 2: Start the Spawner node
Bash

ros2 run turtle_catcher spawner

Terminal 3: Start the Controller node
Bash

ros2 run turtle_catcher controller

👨‍💻 Author

Abina Abey
