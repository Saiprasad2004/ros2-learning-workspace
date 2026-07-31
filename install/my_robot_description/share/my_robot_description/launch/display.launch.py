from launch import LaunchDescription
from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    urdf_file = os.path.join(
        get_package_share_directory("my_robot_description"),
        "urdf",
        "my_robot.urdf",
    )

    with open(urdf_file, "r") as file:
        robot_description = file.read()

    rviz_config = os.path.join(
        get_package_share_directory("my_robot_description"),
        "rviz",
        "my_robot.rviz",
    )

    return LaunchDescription([
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[{"robot_description": robot_description}],
        ),

        Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
        ),

        Node(
            package="rviz2",
            executable="rviz2",
            arguments=["-d", rviz_config],
        ),
    ])