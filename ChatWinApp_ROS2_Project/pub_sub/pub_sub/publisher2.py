#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class subscriberTalker(Node):

    def __init__(self):
        super().__init__("publisherNode2")
        self.pub_ = self.create_publisher(String, "/topic", 10)
        self.get_logger().info("publisherNode2 started...")
        self.timer_ = self.create_timer(1, self.messagePublisher)
        
    def messagePublisher(self):
        message = String()
        message.data = "She: " + input("Enter the reply here:")
        self.pub_.publish(message)
        while message.data == "stop":
            self.messagePublisher()
            

def main(args = None):
    rclpy.init(args=args)
    node = subscriberTalker()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()