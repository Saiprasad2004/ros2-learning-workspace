from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    pkg_path = get_package_share_directory("my_robot_description")

    world = os.path.join(
        pkg_path,
        "worlds",
        "empty.world"
    )

    urdf = os.path.join(
        pkg_path,
        "urdf",
        "my_robot.urdf"
    )

    gazebo = ExecuteProcess(
        cmd=["gz", "sim", world],
        output="screen"
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{
            "robot_description": open(urdf).read()
        }]
    )

    spawn = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-name", "my_robot",
            "-topic", "robot_description"
        ],
        output="screen"
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn
    ])