import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import sys

class UserInputPublisher(Node):
    def __init__(self):
        super().__init__('user_input_publisher')
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        self.get_logger().info('Ready to publish. Enter your message:')

    def publish_message(self, user_input):
        msg = String()
        msg.data = user_input
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    node = UserInputPublisher()

    try:
        while rclpy.ok():
            user_input = input("Enter message: ")
            if user_input.lower() == 'quit':
                break
            node.publish_message(user_input)
            
    except KeyboardInterrupt:
        pass
        
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()