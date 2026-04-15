#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        
        # Subscriptions and Publishers
        self.pose_subscriber = self.create_subscription(Pose, 'turtle1/pose', self.pose_callback, 10)
        self.target_subscriber = self.create_subscription(Pose, 'turtle_target', self.target_callback, 10)
        self.cmd_vel_publisher = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)

        # State variables
        self.current_pose = None
        self.target_pose = None
        
        # Control loop runs at 10Hz
        self.timer = self.create_timer(0.1, self.control_loop)

    def pose_callback(self, msg):
        self.current_pose = msg

    def target_callback(self, msg):
        self.target_pose = msg
        self.get_logger().info("New target acquired! Initiating chase.")

    def control_loop(self):
        if self.current_pose is None or self.target_pose is None:
            return

        # 1. Calculate distance to target (Pythagorean theorem)
        dist_x = self.target_pose.x - self.current_pose.x
        dist_y = self.target_pose.y - self.current_pose.y
        distance = math.sqrt(dist_x**2 + dist_y**2)

        msg = Twist()

        # 2. Proportional Control Logic
        if distance > 0.5: # 0.5 is our "catch" threshold
            # Linear velocity (faster when further away)
            msg.linear.x = 2.0 * distance 

            # Angular velocity (steer towards target)
            target_angle = math.atan2(dist_y, dist_x)
            angle_diff = target_angle - self.current_pose.theta

            # Normalize angle to take the shortest turn (-pi to pi)
            angle_diff = math.atan2(math.sin(angle_diff), math.cos(angle_diff))
            
            msg.angular.z = 6.0 * angle_diff
        else:
            # We caught it! Stop moving.
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.get_logger().info("Target caught!")
            self.target_pose = None # Clear target until a new one is published

        self.cmd_vel_publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
