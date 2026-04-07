import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        
        # 15 Hz → 1/15 = 0.066 sec
        self.timer = self.create_timer(1/15, self.publish_msg)

    def publish_msg(self):
        msg = String()
        msg.data = "Hello ROS2"
        self.publisher_.publish(msg)
        print("Publishing at 15 Hz")

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
