#include "rclcpp/rclcpp.hpp"

class HelloWorldNode : public rclcpp::Node
{
public:
  HelloWorldNode() : Node("hello_world_node")
  {
    timer_ = create_wall_timer(std::chrono::milliseconds(500), std::bind(&HelloWorldNode::timerCallback, this));
  }

private:
  void timerCallback()
  {
    RCLCPP_INFO(get_logger(), "Hello World!!!");
  }

private:
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);

  auto node = std::make_shared<HelloWorldNode>();

  rclcpp::spin(node);

  rclcpp::shutdown();

 return EXIT_SUCCESS;
}