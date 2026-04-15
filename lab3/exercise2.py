import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class Square(Node):
    def __init__(self):
        super().__init__('square_node')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
    def forward(self):
        msg = Twist()
        msg.linear.x = 0.2
        for _ in range(20):
            self.pub.publish(msg)
            time.sleep(0.1)
        
    def turn(self):
        msg = Twist()
        msg.angular.z = 1.0
        for _ in range(16): # adjust for 90 degrees
            self.pub.publish(msg)
            time.sleep(0.1)
            
    def stop_robot(self):
        msg = Twist()
        for _ in range(10):
            self.pub.publish(msg)
            time.sleep(0.05)
        self.get_logger().info('Robot stopped')

def main():
    rclpy.init()
    node = Square()
    
    try:
        while rclpy.ok():
            for _ in range(4):
                node.forward()
                node.turn()
            break
    except KeyboardInterrupt:
        pass
    finally:
        node.stop_robot()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()