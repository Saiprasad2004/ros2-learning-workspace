from launch import LaunchDescription
from launch import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.action import Node

def generate_launch_description():

    robot_name = LaunchConfiguration("robot_name")

    return LaunchDescription([

        DeclareLaunchArgument(
            "robot_name",
            default_value = "robot1"
        ),

        Node(
        package="my_first_robot",
        executable="publisher_node", 
        name="robot1_publisher",
        output="screen"
        ),

        Node(
        package="my_first_robot",
        executable="subscriber_node"
        ),

        Node(
        package="my_first_robot",
        executable="timer_node"
        )
    ])
