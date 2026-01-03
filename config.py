#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import platform

class Config:
    """应用程序配置"""
    
    # 固定时间设置
    FIXED_START_TIME = "10:00:00"
    FIXED_END_TIME = "01:00:00"
    
    # 默认设置
    DEFAULT_MIN_LENGTH = 200
    DEFAULT_WINDOW_SIZE = "680x900"
    DEFAULT_WINDOW_TITLE = "Telegram Long Message Counting Tool"
    
    # 字体设置
    FONTS = {
        'title': ('Arial', 14, 'bold'),
        'header': ('Arial', 10, 'bold'),
        'normal': ('Arial', 10),
        'result': ('Arial', 12),
        'monospace': ('Consolas', 10),
        'small': ('Arial', 9),
    }
    
    # 应用程序信息
    APP_NAME = "Telegram Long Message Counting Tool"
    VERSION = "1.1.0"
    AUTHOR = "MrQGamer13"

    TITLE_LOGO = "assets/icons/message-search-white.png"

    # Logo路径配置（根据主题自动选择）
    @staticmethod
    def get_logo_path(is_dark_mode):
        """根据主题获取Logo路径"""
        if is_dark_mode:
            # 深色主题Logo路径
            return {
                # 'window_icon': 'assets/icons/app-icon-dark.ico',  # 窗口图标
                'title_logo': 'assets/icons/message-search-white.png',  # 标题Logo
                'fallback_text': '🔍'  # 备用文本图标
            }
        else:
            # 浅色主题Logo路径
            return {
                # 'window_icon': 'assets/icons/app-icon-light.ico',  # 窗口图标
                'title_logo': 'assets/icons/message-search-Dark.png',  # 标题Logo
                'fallback_text': '📊'  # 备用文本图标
            }
    
    @staticmethod
    def get_system_info():
        """获取系统信息"""
        return {
            'system': platform.system(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'python_version': platform.python_version(),
        }