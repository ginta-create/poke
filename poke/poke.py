#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ginta Uchiyama
# SPDX-License-Identifier: BSD-3-Clause

import requests
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

BASE_URL = 'https://pokeapi.co/api/v2/pokemon/'
