#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
from turtlesim.msg import Pose
import random
import math

class TurtleSpawner(Node):
    def __init__(self):
        super().__init__('turtle_spawner')
        # Publisher to announce where the new turtle is
        self.target_publisher = self.create_publisher(Pose, 'turtle_target', 10)
        
        # Client to call the spawn service
        self.spawn_client = self.create_client(Spawn, 'spawn')
        
        # Timer to spawn a turtle every 4 seconds
        self.timer = self.create_timer(4.0, self.spawn_turtle)
        self.turtle_counter = 2 # turtle1 already exists

    def spawn_turtle(self):
        # Wait for the spawn service to be active
        while not self.spawn_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /spawn service...')

        request = Spawn.Request()
        request.x = random.uniform(1.0, 10.0)
        request.y = random.uniform(1.0, 10.0)
        request.theta = random.uniform(0.0, 2*math.pi)
        request.name = f"turtle_{self.turtle_counter}"

        # Call service asynchronously
        future = self.spawn_client.call_async(request)
        future.add_done_callback(lambda future, req=request: self.publish_target(future, req))
        self.turtle_counter += 1

    def publish_target(self, future, request):
        try:
            future.result()
            # Publish the coordinates of the spawned turtle
            msg = Pose()
            msg.x = request.x
            msg.y = request.y
            self.target_publisher.publish(msg)
            self.get_logger().info(f"Spawned target at X: {request.x:.2f}, Y: {request.y:.2f}")
        except Exception as e:
            self.get_logger().error(f"Spawn failed: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawner()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
