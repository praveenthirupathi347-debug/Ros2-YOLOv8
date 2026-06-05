import rclpy
#from rclpy.node import Node

def main(args=None):
    rclpy.init(args=args)

    node = rclpy.create_node('hello_world_node')
    #node = Node('hello_world_node')

    logger = node.get_logger()
    rate = node.create_rate(2) 
    while rclpy.ok():
        logger.info("Hello World!!!")
        #print("Hello World!!!")

        rclpy.spin_once(node)
        rate.sleep()

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()