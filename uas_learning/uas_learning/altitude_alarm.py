import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class AltitudeAlarm(Node):
    def __init__(self):
        super().__init__('altitude_alarm')
        self.declare_parameter('max_altitude', 8.0)
        self.create_subscription(Float32, '/demo/altitude', self.on_altitude, 10)

    def on_altitude(self, msg):
        limit = self.get_parameter('max_altitude').value
        if msg.data > limit:
            self.get_logger().warn(f'Too high: {msg.data:.1f} m (limit {limit} m)')


def main():
    rclpy.init()
    rclpy.spin(AltitudeAlarm())


if __name__ == '__main__':
    main()

