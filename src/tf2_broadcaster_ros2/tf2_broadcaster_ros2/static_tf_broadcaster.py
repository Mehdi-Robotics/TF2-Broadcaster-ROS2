import rclpy
from rclpy.node import Node
from tf2_ros import StaticTransformBroadcaster
from geometry_msgs.msg import TransformStamped


class StaticTFBroadcasterNode(Node):
    def __init__(self):
        super().__init__('static_tf_broadcaster')
        self._broadcaster = StaticTransformBroadcaster(self)
        self._publish_static_transforms()

    def _publish_static_transforms(self):
        now = self.get_clock().now().to_msg()

        # base_link -> laser_frame : LiDAR monté à l'avant du robot
        t1 = TransformStamped()
        t1.header.stamp = now
        t1.header.frame_id = 'base_link'
        t1.child_frame_id = 'laser_frame'
        t1.transform.translation.x = 0.2
        t1.transform.translation.y = 0.0
        t1.transform.translation.z = 0.1
        t1.transform.rotation.w = 1.0

        # base_link -> imu_frame : IMU au centre du robot
        t2 = TransformStamped()
        t2.header.stamp = now
        t2.header.frame_id = 'base_link'
        t2.child_frame_id = 'imu_frame'
        t2.transform.translation.x = 0.0
        t2.transform.translation.y = 0.0
        t2.transform.translation.z = 0.05
        t2.transform.rotation.w = 1.0

        self._broadcaster.sendTransform([t1, t2])
        self.get_logger().info(
            'Transforms statiques publiées :\n'
            '  base_link -> laser_frame (x=0.2, z=0.1)\n'
            '  base_link -> imu_frame   (z=0.05)\n'
            'Vérifier avec : ros2 run tf2_ros tf2_echo base_link laser_frame'
        )


def main(args=None):
    rclpy.init(args=args)
    node = StaticTFBroadcasterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
