#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

class OdomRelay(Node):
    def __init__(self):
        super().__init__('odom_relay')
        # Subscribe topic gốc
        self.sub = self.create_subscription(
            Odometry,
            '/diff_cont/odom',
            self.cb,
            10)
        # Publish sang topic /odom
        self.pub = self.create_publisher(Odometry, '/odom', 10)

    def cb(self, msg):
        # Relay thẳng message
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = OdomRelay()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
