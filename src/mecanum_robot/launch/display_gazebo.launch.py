from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_path = get_package_share_directory('mecanum_robot')
    #urdf_file = os.path.join(pkg_path, 'urdf', 'Mecanum_Robot.urdf')
    urdf_file = os.path.join(pkg_path, 'urdf', 'realrobot.urdf')

    # Gazebo simulator
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('gazebo_ros'),
                         'launch', 'gazebo.launch.py')
        )
    )

    # Spawn robot entity into Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'realrobot', '-file', urdf_file],
        
        output='screen'
    )

    # Robot State Publisher (để publish TF)
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': open(urdf_file).read()}],
        output='screen'
    )

    return LaunchDescription([
        gazebo_launch,
        spawn_entity,
        robot_state_publisher
    ])
