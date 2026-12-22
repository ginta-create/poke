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
