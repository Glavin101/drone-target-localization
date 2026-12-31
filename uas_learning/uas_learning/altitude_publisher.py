import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class AltitudePublisher(Node):
    def __init__(self):
        super().__init__('altitude_publisher')
        self.publisher = self.create_publisher(Float32, '/demo/altitude', 10)
        self.timer = self.create_timer(0.1, self.publish_altitude)
        self.t = 0.0

    def publish_altitude(self):
        msg = Float32()
        msg.data = 5.0 + 5.0 * math.sin(self.t)  # between 0 and 10 m
        self.publisher.publish(msg)
        self.t += 0.05


def main():
    rclpy.init()
    rclpy.spin(AltitudePublisher())


if __name__ == '__main__':
    main()
