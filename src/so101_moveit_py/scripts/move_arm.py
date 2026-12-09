#!/usr/bin/env python3

import rclpy
from rclpy.action import ActionClient

from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

import time


class ArmClient:

    def __init__(self, node):
        self.node = node

        self.client = ActionClient(
            node,
            FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )

        self.gripper_client = ActionClient(
            node,
            FollowJointTrajectory,
            '/gripper_controller/follow_joint_trajectory'
        )

    def send_arm_goal(self):

        goal_msg = FollowJointTrajectory.Goal()

        goal_msg.trajectory.joint_names = [
            'shoulder_pan',
            'shoulder_lift',
            'elbow_flex',
            'wrist_flex',
            'wrist_roll'
        ]

        #Waypoint 1
        point1 = JointTrajectoryPoint()
        point1.positions = [0.3, -0.5, 0.5, 0.2, 0.0]
        point1.time_from_start.sec = 3

        #Waypoint 2
        point2 = JointTrajectoryPoint()
        point2.positions = [-0.3, -0.2, 0.8, -0.2, 0.5]
        point2.time_from_start.sec = 6

        #Waypoint 3
        point3 = JointTrajectoryPoint()
        point3.positions = [0.0, 0.0, 0.0, 0.0, 0.0]
        point3.time_from_start.sec = 9

        goal_msg.trajectory.points.append(point1)
        goal_msg.trajectory.points.append(point2)
        goal_msg.trajectory.points.append(point3)

        print("Sending trajectory...")
        print(f"Waypoints: {len(goal_msg.trajectory.points)}")

        self.client.wait_for_server()

        future = self.client.send_goal_async(goal_msg)

        rclpy.spin_until_future_complete(self.node, future)

        goal_handle = future.result()

        if goal_handle.accepted:
            print("Arm goal accepted by controller")
        else:
            print("Arm goal rejected by controller")

    def send_gripper_goal(self, position):

        goal_msg = FollowJointTrajectory.Goal()

        goal_msg.trajectory.joint_names = ['gripper']

        point = JointTrajectoryPoint()
        point.positions = [position]
        point.time_from_start.sec = 2

        goal_msg.trajectory.points.append(point)

        print("Sending gripper trajectory...")
        print(f"Position: {position}")

        self.gripper_client.wait_for_server()

        future = self.gripper_client.send_goal_async(goal_msg)

        rclpy.spin_until_future_complete(self.node, future)

        goal_handle = future.result()

        if goal_handle.accepted:
            print("Gripper goal accepted by controller")
            result_future = goal_handle.get_result_async()
            rclpy.spin_until_future_complete(
                self.node,
                result_future
            )
            print("Gripper motion completed")
        else:
            print("Gripper goal rejected by controller")


def main():

    rclpy.init()

    node = rclpy.create_node("so101_test_move")

    arm = ArmClient(node)

    print("Opening gripper...")
    arm.send_gripper_goal(1.7)

    time.sleep(3)

    print("Moving arm to waypoints...")
    arm.send_arm_goal()
    time.sleep(10)

    print("Closing gripper...")
    arm.send_gripper_goal(-0.15)

    rclpy.shutdown()


if __name__ == "__main__":
    main()