import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile
from std_msgs.msg import String


class HelloworldSubscriber(Node):

    def __init__(self):
        super().__init__('Helloworld_subscriber')

        # 서브스크라이버 데이터를 버퍼에 10개까지 저장
        qos_profile = QoSProfile(depth=10)          
        self.helloworld_subscriber = self.create_subscription(
            String,
            'helloworld',
            self.subscribe_topic_message,
            qos_profile)                    # 메시지 타입, 토픽 이름, 콜백 함수, QoS

    def subscribe_topic_message(self, msg):
        # 데이터를 받으면 logging
        self.get_logger().info('Received message: {0}'.format(msg.data)) 


def main(args=None):

    # 초기화
    rclpy.init(args=args)           

    # 클래스 생성
    node = HelloworldSubscriber()   
    try:
        # 콜백함수 실행
        rclpy.spin(node)            
    except KeyboardInterrupt:
        # 시그널 시 정지
        node.get_logger().info('Keyboard Interrupt (SIGINT)')   
    finally:
        # 노드 소멸
        node.destroy_node()         

        # 노드 종료
        rclpy.shutdown()            


if __name__ == '__main__':
    main()