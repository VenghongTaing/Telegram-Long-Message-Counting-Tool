#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import ttkbootstrap as ttk
import platform
import subprocess

class ThemeManager:
    """主题管理器 - 使用ttkbootstrap"""
    
    def __init__(self):
        self.is_dark_mode = self.detect_system_theme()
        self.current_theme = 'darkly' if self.is_dark_mode else 'morph'
        self.style = None
        self.theme_colors = self.get_theme_colors()
    
    def detect_system_theme(self):
        """检测系统主题"""
        try:
            system = platform.system()
            
            if system == "Windows":
                import winreg
                key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                                    r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize")
                value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
                winreg.CloseKey(key)
                return value == 0  # 0表示深色模式
        except:
            pass
        return False
    
    def create_style(self, root):
        """创建ttkbootstrap样式"""
        self.style = ttk.Style(theme=self.current_theme)
        return self.style
    
    def get_theme_colors(self):
        """根据主题返回按钮颜色配置"""
        if self.is_dark_mode:
            return {
                # 深色主题按钮颜色
                'start_button': 'success',      # 开始统计 - 绿色
                'clear_button': 'light',        # 清空结果 - 浅色
                'theme_button': 'warning',      # 切换主题 - 黄色
                'export_button': 'info',        # 导出结果 - 青色
                'help_button': 'secondary',     # 使用帮助 - 灰色
                'exit_button': 'danger',        # 退出程序 - 红色
            }
        else:
            return {
                # 浅色主题按钮颜色
                'start_button': 'primary',      # 开始统计 - 蓝色
                'clear_button': 'dark',         # 清空结果 - 深色
                'theme_button': 'warning',      # 切换主题 - 黄色
                'export_button': 'info',        # 导出结果 - 青色
                'help_button': 'secondary',     # 使用帮助 - 灰色
                'exit_button': 'danger',        # 退出程序 - 红色
            }
        
    def get_button_color(self, button_type):
        """获取指定类型按钮的颜色"""
        return self.theme_colors.get(button_type, 'secondary')
    
    def create_style(self, root):
        """创建ttkbootstrap样式"""
        self.style = ttk.Style(theme=self.current_theme)
        return self.style
    
    def get_colors(self):
        """获取当前主题的颜色"""
        # 返回一些基本颜色
        if self.is_dark_mode:
            return {
                'primary': '#0d6efd',
                'secondary': '#6c757d',
                'success': '#198754',
                'info': '#0dcaf0',
                'warning': '#ffc107',
                'danger': '#dc3545',
                'light': '#f8f9fa',
                'dark': '#212529',
                'bg': '#212529',
                'fg': '#f8f9fa'
            }
        else:
            return {
                'primary': '#0d6efd',
                'secondary': '#6c757d',
                'success': '#198754',
                'info': '#0dcaf0',
                'warning': '#ffc107',
                'danger': '#dc3545',
                'light': '#212529',
                'dark': '#f8f9fa',
                'bg': '#ffffff',
                'fg': '#212529'
            }
    
    def change_theme(self, theme_name):
        """更改主题"""
        self.current_theme = theme_name
        self.is_dark_mode = 'dark' in theme_name.lower()
        self.theme_colors = self.get_theme_colors()  # 更新颜色配置
        if self.style:
            self.style.theme_use(theme_name)
        return self.is_dark_mode
    
    def toggle_dark_light(self):
        """切换深浅模式"""
        if self.is_dark_mode:
            # 切换到浅色主题
            self.current_theme = 'morph'
            self.is_dark_mode = False
        else:
            # 切换到深色主题
            self.current_theme = 'darkly'
            self.is_dark_mode = True

        # 更新颜色配置
        self.theme_colors = self.get_theme_colors()
        
        if self.style:
            self.style.theme_use(self.current_theme)
        return self.current_theme
    
    def get_theme_status(self):
        """获取主题状态"""
        return "🌙 深色模式" if self.is_dark_mode else "☀️ 浅色模式"
    
    # def get_theme_list(self):
    #     """获取所有可用主题"""
    #     # 返回一些常用主题
    #     themes = [
    #         'morph', 'litera', 'journal', 'flatly', 'cosmo', 
    #         'minty', 'lumen', 'sandstone', 'yeti', 'pulse',
    #         'united', 'superhero', 'darkly', 'solar', 'cyborg'
    #     ]
    #     return themes
    
