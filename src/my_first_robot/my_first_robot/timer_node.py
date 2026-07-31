import rclpy
from rclpy.node import Node


class TimerNode(Node):

    def __init__(self):
        super().__init__("timer_node")

        self.timer = self.create_timer(
            1.0,
            self.say_hello
        )

    def say_hello(self):
        self.get_logger().info("Hello every second!")


def main(args=None):
    rclpy.init(args=args)

    node = TimerNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()