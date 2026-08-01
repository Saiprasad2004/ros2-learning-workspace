# ROS 2 Learning Workspace 🤖

A personal ROS 2 learning workspace built while learning robotics fundamentals with **ROS 2 Jazzy**, **Python**, **URDF**, **RViz**, and **Gazebo**.

This repository contains hands-on exercises, ROS 2 nodes, services, launch files, and a simulated four-wheel robot.

## 🛠️ Technologies

* ROS 2 Jazzy
* Python
* Ubuntu Linux
* URDF
* RViz2
* Gazebo
* colcon
* Git & GitHub

## 📁 Workspace Structure

```text
ros2_ws/
├── src/
│   ├── my_first_robot/
│   │   ├── launch/
│   │   │   └── my_robot.launch.py
│   │   ├── my_first_robot/
│   │   │   ├── hello_node.py
│   │   │   ├── timer_node.py
│   │   │   ├── publisher_node.py
│   │   │   ├── subscriber_node.py
│   │   │   ├── add_two_ints_client.py
│   │   │   ├── add_two_ints_server.py
│   │   │   └── action.py
│   │   ├── package.xml
│   │   ├── setup.py
│   │   └── setup.cfg
│   │
│   └── my_robot_description/
│       ├── launch/
│       │   ├── display.launch.py
│       │   └── gazebo.launch.py
│       ├── urdf/
│       │   └── my_robot.urdf
│       ├── rviz/
│       │   └── my_robot.rviz
│       ├── worlds/
│       │   └── empty.world
│       ├── package.xml
│       ├── setup.py
│       └── setup.cfg
│
├── .gitignore
├── README.md
└── robot.txt
```

## 📚 What I Am Learning

### ROS 2 Fundamentals

* ROS 2 packages and workspaces
* Nodes
* Topics
* Publishers and subscribers
* Services
* Service clients and servers
* Timers
* Launch files
* ROS 2 commands and package management
* Building packages with colcon

### Robot Simulation

* Robot description using URDF
* Visualizing robots in RViz2
* Simulating robots in Gazebo
* Launching robot simulation environments
* Understanding the relationship between robot description, visualization, and simulation

## 🚀 Setup

Clone the repository:

```bash
git clone https://github.com/Saiprasad2004/ros2-learning-workspace.git
cd ros2-learning-workspace
```

Source ROS 2 Jazzy:

```bash
source /opt/ros/jazzy/setup.bash
```

Build the workspace:

```bash
colcon build
```

Source the workspace:

```bash
source install/setup.bash
```

## ▶️ Running the Examples

### Hello Node

```bash
ros2 run my_first_robot hello_node
```

### Timer Node

```bash
ros2 run my_first_robot timer_node
```

### Publisher

```bash
ros2 run my_first_robot publisher_node
```

### Subscriber

In another terminal:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run my_first_robot subscriber_node
```

## 🤖 Robot Visualization

To visualize the robot using RViz2:

```bash
ros2 launch my_robot_description display.launch.py
```

## 🌍 Gazebo Simulation

To launch the robot simulation:

```bash
ros2 launch my_robot_description gazebo.launch.py
```

## 🧹 Build Files

Generated ROS 2 directories are intentionally excluded from Git:

```text
build/
install/
log/
```

These directories are recreated locally when the workspace is built with `colcon`.

## 📈 Learning Progress

This repository is continuously updated as I learn more about ROS 2 and robotics simulation.

Future areas include:

* ROS 2 parameters
* Actions
* TF2
* Robot state publishing
* Sensors
* Differential-drive control
* Gazebo plugins
* Navigation
* ROS 2 Control
* Autonomous robotics

## 👨‍💻 Author

**P. Sai Prasad**

B.Tech – Electronics & Communication Engineering

Interested in:

* Robotics
* Embedded Systems
* Computer Vision
* ROS 2
* Autonomous Systems
