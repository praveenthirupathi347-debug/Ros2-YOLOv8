import os

from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node

# this is the function launch  system will look for
def generate_launch_description():

    # create launch description object
    ld = LaunchDescription()

    # node
    test_py_node = Node(
        package='pkg_python_test',
        executable='test_py',
        parameters=[],
        arguments=[],
        output="screen",
    )

    ld.add_action(test_py_node)

    # return launch description object
    return ld