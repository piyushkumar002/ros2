#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class publisherTalker(Node):

    def __init__(self):
        super().__init__("publisherNode1")
        self.pub_ = self.create_publisher(String, "/topic", 10)
        self.get_logger().info("publisherNode1 started...")
        self.timer_ = self.create_timer(1, self.messagePublisher)
        
    def messagePublisher(self):
        message = String()
        message.data = "Me: " + input("Enter the message here:")
        self.pub_.publish(message)
        
            

def main(args = None):
    rclpy.init(args=args)
    node = publisherTalker()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()