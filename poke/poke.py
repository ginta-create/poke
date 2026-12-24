#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ginta Uchiyama
# SPDX-License-Identifier: BSD-3-Clause

import requests
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

BASE_URL = 'https://pokeapi.co/api/v2/pokemon/'


def parse_pokemon_data(data):
    name = data.get('name', 'unknown')
    pokemon_id = data.get('id', -1)

    height_m = data.get('height', 0) / 10.0
    weight_kg = data.get('weight', 0) / 10.0

    types = [t['type']['name'] for t in data.get('types', [])]
    stats = {s['stat']['name']: s['base_stat'] for s in data.get('stats', [])}

    hp = stats.get('hp', '?')
    attack = stats.get('attack', '?')
    defense = stats.get('defense', '?')
    speed = stats.get('speed', '?')

    return (
        f'ID: {pokemon_id} | Name: {name} | '
        f'Type: {", ".join(types)} | '
        f'Height: {height_m}m | Weight: {weight_kg}kg | '
        f'HP: {hp}, ATK: {attack}, DEF: {defense}, SPD: {speed}'
    )


class PokemonPublisher(Node):

    def __init__(self):
        super().__init__('pokemon_publisher')
        self.declare_parameter('pokemon', 'pikachu')
        self.declare_parameter('publish_interval', 10.0)

        self.pokemon_name = self.get_parameter('pokemon').get_parameter_value().string_value
        self.interval = self.get_parameter('publish_interval').get_parameter_value().double_value

        if self.interval <= 0.0:
            self.get_logger().warning('publish_interval must be > 0. Using default 10.0.')
            self.interval = 10.0

        self.publisher_ = self.create_publisher(String, 'pokemon_info', 10)
        self.cache = {}

        self.timer = self.create_timer(self.interval, self.publish_info)
        self.get_logger().info(f'PokemonPublisher started for: {self.pokemon_name}')
        self.publish_info()

    def fetch_pokemon_data(self, name_or_id):
        key = str(name_or_id).lower().strip()
        if key in self.cache:
            return self.cache[key]

        url = f'{BASE_URL}{key}'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        self.cache[key] = data
        return data

    def publish_info(self):
        try:
            data = self.fetch_pokemon_data(self.pokemon_name)
            msg = String()
            msg.data = parse_pokemon_data(data)
            self.publisher_.publish(msg)
            self.get_logger().info(f'Published: {msg.data}')
        except (requests.RequestException, ValueError) as e:
            self.get_logger().error(f'PokéAPI取得エラー: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = PokemonPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
