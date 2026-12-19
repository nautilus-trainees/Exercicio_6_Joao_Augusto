#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
 
 
class Smartphone(Node): # Modifique o nome da classe conforme a responsabilidade
	def __init__(self):
		super().__init__("smartphone") # Modifique o identificador do nó no grafo ROS 2
		self.subscriber_ = self.create_subscription(
			String, "robot_news", self.callback_robot_news, 10)
		self.get_logger().info("Smartphone foi inicializado")

	def callback_robot_news(self, msg: String):
		self.get_logger().info(msg.data)
		
 
def main(args=None):
	rclpy.init(args=args)
	node = Smartphone()
	rclpy.spin(node) # Mantém o nó ativo processando callbacks e temporizadores
	rclpy.shutdown()
 
 
if __name__ == "__main__":
	main()