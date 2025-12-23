import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Lấy đường dẫn gói turtlebot3_gazebo
    pkg_turtlebot3_gazebo = get_package_share_directory('turtlebot3_gazebo')

    return LaunchDescription([
        # 1. Khởi động Gazebo với thế giới trống hoặc thế giới mặc định
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_turtlebot3_gazebo, 'launch', 'turtlebot3_world.launch.py')
            ),
        ),

        # 2. Chạy Node tránh vật cản do mình viết
        Node(
            package='obstacle_avoidance',
            executable='avoidance_node',
            name='avoidance_node',
            output='screen'
        ),
    ])

