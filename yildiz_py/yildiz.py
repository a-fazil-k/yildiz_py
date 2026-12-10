import math
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_srvs.srv import Empty


class YildizCizen(Node):
    def __init__(self):
        super().__init__('yildiz_cizen')
        self.declare_parameter('kenar', 4.0)

        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.clear_client = self.create_client(Empty, '/clear')

    def ekrani_temizle(self):
        while not self.clear_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('/clear servisi bekleniyor...')
        future = self.clear_client.call_async(Empty.Request())
        rclpy.spin_until_future_complete(self, future)

    def ilerle(self, hiz, mesafe):
        msg = Twist()
        msg.linear.x = float(hiz)

        sure = mesafe / hiz
        baslangic = time.time()
        while time.time() - baslangic < sure:
            self.pub.publish(msg)
            time.sleep(0.01)

        msg.linear.x = 0.0
        self.pub.publish(msg)
        time.sleep(0.1)

    def don(self, hiz_derece, derece, saga_mi):
        msg = Twist()
        hiz_rad = math.radians(hiz_derece)
        msg.angular.z = -hiz_rad if saga_mi else hiz_rad

        sure = derece / hiz_derece
        baslangic = time.time()
        while time.time() - baslangic < sure:
            self.pub.publish(msg)
            time.sleep(0.01)

        msg.angular.z = 0.0
        self.pub.publish(msg)
        time.sleep(0.1)

    def yildiz_ciz(self):
        kenar = self.get_parameter('kenar').get_parameter_value().double_value

        # Merkezden baslangic kosesine gec
        self.don(45.0, 90.0, False)        # sola 90 derece don
        self.ilerle(2.0, kenar * 0.12)     # biraz yukari cik
        self.don(45.0, 90.0, False)        # sola 90 derece don
        self.ilerle(2.0, kenar / 2.0)      # sola kay
        self.don(45.0, 180.0, True)        # saga 180 derece don

        self.ekrani_temizle()

        # 5 koseli yildizi ciz
        for _ in range(5):
            self.ilerle(2.0, kenar)
            self.don(45.0, 144.0, True)


def main(args=None):
    rclpy.init(args=args)
    node = YildizCizen()
    time.sleep(0.5)
    node.yildiz_ciz()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
