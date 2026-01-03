#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram消息统计工具 - 主入口
可以通过 python -m telegram_message_counter 运行
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import main

if __name__ == "__main__":
    main()