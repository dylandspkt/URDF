from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_share = get_package_share_directory('mecanum_robot')

    urdf_file = os.path.join(pkg_share, 'urdf', 'MobileRobot_V1.SLDASM.urdf')
    controller_config = os.path.join(pkg_share, 'config', 'diff_drive.yaml')

    return LaunchDescription([

        # Robot State Publisher
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            name="robot_state_publisher",
            parameters=[{"use_sim_time": False}],
            arguments=[urdf_file],
            output="screen"
        ),

        # Joint State Publisher GUI (để test joint)
        Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
        ),

        # Controller Manager (ros2_control)
      Node(
    package="controller_manager",
    executable="ros2_control_node",
    parameters=[
        {"robot_description": open(urdf_file).read()},
        controller_config
    ],
    output="screen"
),

   # Relay từ /diff_cont/odom -> /odom
        Node(
            package="mecanum_robot",
            executable="relay_odom.py",
            name="odom_relay",
            output="screen"
        ),


       # Spawner cho Joint State Broadcaster
        Node(
            package="controller_manager",
            executable="spawner",
            arguments=["joint_state_broadcaster", "--controller-manager", "/controller_manager"],
            output="screen"
        ),

        # Spawner cho Diff Drive Controller
        Node(
                package="controller_manager",
                executable="spawner",
                arguments=["diff_cont", "--controller-manager", "/controller_manager"],
                output="screen"
            ),

        # RViz (nếu có file config rviz thì load, không thì mở trắng)
        Node(
            package="rviz2",
            executable="rviz2",
            output="screen"
        ),
    ])
