import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Circle(Node):
    def __init__(self):
        super().__init__('circle_node')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.move)
        
    def move(self):
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.2
        self.pub.publish(msg)
        
    def stop_robot(self):
        msg = Twist()
        self.pub.publish(msg)
        self.get_logger().info('Robot stopped.')
        
def main():
    rclpy.init()
    node = Circle()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.stop_robot()
        node.destroy_node()
        rclpy.shutdown()
    
if __name__ == '__main__':
    main()