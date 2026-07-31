import rclpy
from rclpy.node import Node

from rclpy.action import ActionServer
from my_robot_interfaces.action import CountUntil

class CountUntilServer(Node):
    def __init__(self):
        super().__init__("count_until_server")

        self.action_server = ActionServer(
            self,
            CountUntil,
            "count_until",
            self.execute_callback
        )

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_number
        feedback = CountUntil.Feedback()
        feedback.current_number = 1
        goal_handle.publish_feedback(feedback)

        result = CountUntil.Result()
        result.success = True
        goal_handle.succeed()
        return result