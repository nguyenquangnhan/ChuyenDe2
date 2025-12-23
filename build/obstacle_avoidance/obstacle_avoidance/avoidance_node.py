#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class ObstacleAvoidance(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance_node')
        # Tạo Publisher để điều khiển robot
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        # Tạo Subscriber để nhận dữ liệu Lidar
        self.subscription = self.create_subscription(
            LaserScan,
            'scan',
            self.scan_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info('Obstacle Avoidance Node Started')

    def scan_callback(self, msg):
        # Logic xử lý dữ liệu Lidar
        # Lưu ý: Ranges trong ROS 2 có thể chứa giá trị inf (vô cực)
        
        # Lấy dữ liệu góc nhìn phía trước, trái, phải
        # Ranges của Turtlebot3 là 360 độ. 0 là phía trước.
        
        # Xử lý dữ liệu để tránh lỗi index hoặc dữ liệu rỗng
        ranges = msg.ranges
        size = len(ranges)
        
        # Lấy khoảng cách trung bình ở các vùng
        # Phía trước (0 độ +/- 10 độ)
        front = min(ranges[0:20] + ranges[-20:])
        # Bên trái (khoảng 60-90 độ)
        left = min(ranges[60:120])
        # Bên phải (khoảng 270-300 độ, tương ứng index âm)
        right = min(ranges[-120:-60])

        cmd = Twist()

        if front < 0.5:  # Nếu vật cản gần hơn 0.5m
            cmd.linear.x = 0.0
            self.get_logger().warning('Vật cản phía trước! Đang quay...')
            
            if left > right:
                cmd.angular.z = -0.5  # Quay phải (vì bên phải thoáng hơn logic cũ)
            else:
                cmd.angular.z = 0.5   # Quay trái
        else:
            cmd.linear.x = 0.2   # Đi thẳng
            cmd.angular.z = 0.0

        self.publisher_.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        # Dừng robot khi tắt
        stop_cmd = Twist()
        node.publisher_.publish(stop_cmd)
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

