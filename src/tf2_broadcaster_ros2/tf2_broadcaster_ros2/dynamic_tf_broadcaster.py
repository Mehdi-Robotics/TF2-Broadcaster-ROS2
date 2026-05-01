import math

import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped


class DynamicTFBroadcasterNode(Node):
    def __init__(self):
        super().__init__('dynamic_tf_broadcaster')
        self._broadcaster = TransformBroadcaster(self)
        self._timer = self.create_timer(0.05, self._broadcast)  # 20 Hz
        self._angle = 0.0
        self.get_logger().info(
            'Dynamic TF Broadcaster démarré — base_link -> camera_frame (orbite)\n'
            'Vérifier avec : ros2 run tf2_ros tf2_echo base_link camera_frame'
        )

    def _broadcast(self):
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'base_link'
        t.child_frame_id = 'camera_frame'

        # Camera qui orbite autour du robot (rayon 0.3 m)
        t.transform.translation.x = 0.3 * math.cos(self._angle)
        t.transform.translation.y = 0.3 * math.sin(self._angle)
        t.transform.translation.z = 0.2

        # Quaternion correspondant à la rotation autour de Z
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = math.sin(self._angle / 2.0)
        t.transform.rotation.w = math.cos(self._angle / 2.0)

        self._broadcaster.sendTransform(t)

        self._angle += 0.02
        if self._angle >= 2 * math.pi:
            self._angle -= 2 * math.pi


def main(args=None):
    rclpy.init(args=args)
    node = DynamicTFBroadcasterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
