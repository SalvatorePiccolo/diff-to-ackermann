#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
import math


class DiffToAckermann(Node):
    def __init__(self):
        super().__init__('DiffToAckermannNode')

        self.get_logger().info("Conversion Node Initialized")

        self.declare_parameter('wheelbase', 0.55)  # Calculated from URDF
        # Extracted from Gazebo plugin limits
        self.declare_parameter('max_steer', 0.6458)
        # velocity input threshold
        self.declare_parameter('deadzone', 0.03)
        self.declare_parameter('input_topic', '/diff_cmd_vel')
        self.declare_parameter('output_topic', '/cmd_vel')

        self.wheelbase = self.get_parameter('wheelbase').value
        self.max_steer = self.get_parameter('max_steer').value
        self.deadzone = self.get_parameter('deadzone').value
        self.input_topic = self.get_parameter('input_topic').value
        self.output_topic = self.get_parameter('output_topic').value

        self.subscriber = self.create_subscription(
            Twist, self.input_topic, self.callback, 10)
        self.publisher = self.create_publisher(Twist, self.output_topic, 10)

    def calculate_steer_angle(self, linear_vel: float, angular_vel: float) -> float:
        """Compute and clamp steering angle for an Ackermann robot."""
        return max(-self.max_steer,
                   min(math.atan(self.wheelbase * angular_vel / linear_vel), self.max_steer))

    def callback(self, msg: Twist):
        ackermann_msg = Twist()

        # no linear motion -> no movement
        if abs(msg.linear.x) < self.deadzone:
            # if pure rotation requested -> no movement and log
            if abs(msg.angular.z) >= self.deadzone:
                self.get_logger().warn('COMMAND IGNORED: Pure rotation not supported by Ackermann',
                                       throttle_duration_sec=5.0)

            ackermann_msg.linear.x = 0.0
            ackermann_msg.angular.z = 0.0

        else:
            ackermann_msg.linear.x = msg.linear.x
            ackermann_msg.angular.z = self.calculate_steer_angle(
                msg.linear.x, msg.angular.z)

        self.get_logger().debug(
            f'Input: linear={msg.linear.x:.3f} m/s angular={msg.angular.z:.3f} rad/s | '
            f'Output: speed={ackermann_msg.linear.x:.3f} m/s '
            f'steering={math.degrees(ackermann_msg.angular.z):.3f} deg'
        )

        self.publisher.publish(ackermann_msg)


def main(args=None):

    rclpy.init(args=args)
    node = DiffToAckermann()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
