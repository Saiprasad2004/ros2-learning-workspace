from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([
        Node(
            package="my_first_robot",
            executable="publisher_node",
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
