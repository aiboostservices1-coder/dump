#!/usr/bin/env python3
"""
🐉 DARK DORK BOT - ULTIMATE EDITION
SQLi Dumper | Deep Parser | Dark Web Tools | 20 Threads
"""

import os
import sys
import warnings
warnings.filterwarnings('ignore')

# ========== BOT CONFIG ==========
BOT_TOKEN = "8630052047:AAH3lO_cT8kXY1RL-aMsDVpMqc0UFBWAfuY"  # Replace with your bot token
ADMIN_ID = "7967633328"    # Replace with your Telegram ID

# ========== FILE PATHS ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
TOOLS_DIR = os.path.join(BASE_DIR, "tools")

# ========== TOOL PATHS ==========
SQLMAP_PATH = "/usr/bin/sqlmap"
BING_DORK_PATH = os.path.join(TOOLS_DIR, "bing_dork.py")
DUMPER_PATH = os.path.join(TOOLS_DIR, "dumper.py")
PARSER_PATH = os.path.join(TOOLS_DIR, "parser.py")

# ========== SETTINGS ==========
MAX_THREADS = 20
TIMEOUT = 60
MAX_DORKS = 10000
MAX_DUMP_SIZE = 1000000

# ========== USER AGENTS ==========
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
]

# ========== DARK WEB PROXIES ==========
TOR_PROXY = "socks5://127.0.0.1:9050"
HTTP_PROXY = "http://127.0.0.1:8118"

# Create directories
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(TOOLS_DIR, exist_ok=True)