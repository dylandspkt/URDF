from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('mecanum_robot')

    # Đường dẫn tới URDF của realrobot
    # urdf_file = os.path.join(pkg_share, 'urdf', 'realrobot.urdf')
    urdf_file = os.path.join(pkg_share, 'urdf', 'MobileRobot_V1.SLDASM.urdf')

    # File cấu hình RViz (bạn tự tạo trong thư mục rviz)
    rviz_config_file = os.path.join(pkg_share, 'rviz', 'display.rviz')

    return LaunchDescription([
        # Node robot_state_publisher (publish robot_description từ URDF)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': open(urdf_file).read()}],
            output='screen'
        ),

        # Joint State GUI (cho phép chỉnh joint thủ công)
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),

        # RViz2 để visualize robot
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config_file],
            output='screen'
        )
    ])
