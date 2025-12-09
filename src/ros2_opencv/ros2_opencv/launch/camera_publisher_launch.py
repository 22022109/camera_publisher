import launch
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    return launch.LaunchDescription([
        DeclareLaunchArgument(
            'camera_device_number',
            default_value='0',
            description='Camera device index (e.g. 0, 1, 2, ...)' 
        ),
        Node(
            package='ros2_opencv',
            executable='publisher_node',
            name='camera_publisher',
            output='screen',
            parameters=[{'camera_device_number': LaunchConfiguration('camera_device_number')}]
        )
    ])
