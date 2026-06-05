import rclpy
from rclpy.node import Node 

# 퍼블리셔의 QoS 설정을 위해 QoSProfile 클래스를 사용
from rclpy.qos import QoSProfile 
# 퍼블리싱하는 메시지 타입은 std_msgs.msg의 String이므로 import
from std_msgs.msg import String  

# rclpy의 Node 클래스를 상속하여 사용
class HelloworldPublisher(Node): 
    def __init__(self):
        # Node 클래스의 이름을 helloworld_publisher라 지정
        super().__init__('helloworld_publisher') 

        # 퍼블리시할 데이터 버퍼에 10개까지 저장
        qos_profile = QoSProfile(depth=10)       

        # 퍼블리셔 노드 생성 (msg type, topic name, QoS)
        self.helloworld_publisher = self.create_publisher(String, 'helloworld', qos_profile) 

        # 콜백 함수 실행 시 사용되는 타이머로 지정한 값마다 콜백함수를 실행 (timer_period_sec, 발행을 실행할 함수)
        self.timer = self.create_timer(1, self.publish_helloworld_msg) 
        self.count = 0

    # callback function, callback함수를 구현할 때는 멤버함수, lambda, 지역 함수 등으로 선언이 가능하다. 이 때는 멤버함수 사용
    def publish_helloworld_msg(self):
        # 메시지 타입 - String
        msg = String()        

        # 메시지의 data 입력          
        msg.data = 'Hello World: {0}'.format(self.count) 

        # 메시지 발행
        self.helloworld_publisher.publish(msg) 

        # print와 비슷한 함수로 기록용
        self.get_logger().info('Published message: {0}'.format(msg.data)) 
        self.count += 1

def main(args=None):              

    # 초기화       
    rclpy.init(args=args)               

    # node라는 이름으로 클래스 생성
    node = HelloworldPublisher()        
    try:
        # 노드를 spin, 즉 지정된 콜백함수를 실행
        rclpy.spin(node)                
    except KeyboardInterrupt:

        # ctrl+c와 같은 인터럽트 시그널을 받으면 반복을 끝냄
        node.get_logger().info('Keyboard Interrupt (SIGINT)')   
    finally:
        # 노드 소멸
        node.destroy_node() 

        # 노드 종료
        rclpy.shutdown()    

if __name__ == '__main__':
    main()