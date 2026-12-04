#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter  # Yeh add kiya
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

class SimpleJointMover(Node):
    def __init__(self):
        super().__init__("simple_joint_mover")
        
        #Node ko force karo Gazebo ka Sim Time use karne ke liye due to usb persistence
        sim_time_param = Parameter('use_sim_time', Parameter.Type.BOOL, True)
        self.set_parameters([sim_time_param])
        
        self.joint_pub = self.create_publisher(JointTrajectory, "/set_joint_trajectory", 10)
        
        self.timer = self.create_timer(4.0, self.timer_callback)
        self.counter = 0
        
    def timer_callback(self):
        msg = JointTrajectory()
        
        msg.header.stamp = self.get_clock().now().to_msg()  # Ab yeh use_sim_time true hone ki wajah se sahi Gazebo time uthayega
        msg.header.frame_id = "base_link" 
        msg.joint_names = ["base_to_link1"]
        
        point = JointTrajectoryPoint()
        
        if self.counter % 2 == 0:
            point.positions = [1.57]
            self.get_logger().info("Command: Moving to 1.57")
        else:
            point.positions = [-1.57]
            self.get_logger().info("Command: Moving to -1.57")
            
        point.time_from_start.sec = 2
        point.time_from_start.nanosec = 0
        
        msg.points.append(point)
        self.joint_pub.publish(msg)
        
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = SimpleJointMover()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()  