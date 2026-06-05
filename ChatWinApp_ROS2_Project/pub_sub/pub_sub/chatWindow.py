#!usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class chatWin(Node):

    def __init__(self):
        super().__init__("chatWin")
        self.get_logger().info("chat window started...")
        self.chatSub_ = self.create_subscription(String, "/topic", self.chatCallback, 10)

    def chatCallback(self, message):
        if message:
            self.get_logger().info(message.data)
        

def main(args=None):
    rclpy.init(args=args)
    node = chatWin()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()