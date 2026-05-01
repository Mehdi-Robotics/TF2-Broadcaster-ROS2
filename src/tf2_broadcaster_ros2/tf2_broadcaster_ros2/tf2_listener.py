import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer, LookupException, ConnectivityException


class TF2ListenerNode(Node):
    def __init__(self):
        super().__init__('tf2_listener')
        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self)
        self._timer = self.create_timer(1.0, self._lookup_transforms)
        self.get_logger().info('TF2 Listener démarré — affiche les transforms toutes les secondes')

    def _lookup_transforms(self):
        pairs = [
            ('base_link', 'laser_frame'),
            ('base_link', 'imu_frame'),
            ('base_link', 'camera_frame'),
        ]
        for parent, child in pairs:
            try:
                t = self._tf_buffer.lookup_transform(parent, child, rclpy.time.Time())
                tr = t.transform.translation
                ro = t.transform.rotation
                self.get_logger().info(
                    f'{parent} -> {child} | '
                    f'pos=({tr.x:.3f}, {tr.y:.3f}, {tr.z:.3f}) | '
                    f'quat=({ro.x:.3f}, {ro.y:.3f}, {ro.z:.3f}, {ro.w:.3f})'
                )
            except (LookupException, ConnectivityException) as e:
                self.get_logger().warn(f'{parent} -> {child} : non disponible ({e})')


def main(args=None):
    rclpy.init(args=args)
    node = TF2ListenerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
