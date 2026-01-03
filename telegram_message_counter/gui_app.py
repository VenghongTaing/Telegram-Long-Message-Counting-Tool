#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
from datetime import datetime, timedelta
from pathlib import Path
import sys

from config import Config
from theme_manager import ThemeManager
from widgets_manager import WidgetsManager
from message_counter import MessageCounter
from utils.time_utils import TimeUtils

class LongMessageCounterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(f"{Config.APP_NAME} v{Config.VERSION}")
        
        # 存储按钮引用
        self.buttons = {}

        # 设置窗口大小和位置
        self.setup_window()
        
        # 初始化管理器
        self.theme_manager = ThemeManager()
        self.widgets_manager = WidgetsManager(root, self.theme_manager)
        self.message_counter = MessageCounter(Config)
        self.time_utils = TimeUtils()
        
        # 获取当前时间
        self.now = datetime.now()
        
        # 设置变量
        self.setup_variables()
        
        # 应用启动的时候给样式自定义
        self.widgets_manager.setup_styles()
        # 创建界面
        self.create_interface()
        
        # 设置默认时间
        self.set_current_date()
        
        # 更新时间显示
        self.update_time_display()

    def set_window_icon(self):
        """设置窗口图标（根据主题）"""
        try:
            logo_config = Config.get_logo_path(self.theme_manager.is_dark_mode)
            icon_path = logo_config.get('window_icon')
            
            if icon_path and Path(icon_path).exists():
                self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"设置窗口图标失败: {e}")

    def get_title_logo_config(self):
        """获取标题Logo配置"""
        return Config.get_logo_path(self.theme_manager.is_dark_mode)
    
    def setup_window(self):
        """设置窗口属性"""
        # 设置窗口大小
        window_width = 800
        window_height = 900
        
        self.root.geometry(f"{window_width}x{window_height}")
        
        # 设置窗口最小大小
        self.root.minsize(700, 800)
        
        # 设置窗口图标（如果有的话）
        try:
            # 尝试加载图标
            self.root.iconbitmap('assets/icons/search.ico')
        except:
            pass
    
    def setup_variables(self):
        """设置变量"""
        self.file_path = tk.StringVar()
        self.min_length = tk.IntVar(value=Config.DEFAULT_MIN_LENGTH)
        self.start_date = tk.StringVar()
        self.end_date = tk.StringVar()
        self.status_var = tk.StringVar(value="📱 欢迎使用 Telegram 长信息统计工具")
        
        # 进度条变量
        self.progress_value = tk.DoubleVar(value=0)
    
    def create_interface(self):
        """创建界面"""
        # 创建主容器
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill="both", expand=True)
        
        # 创建标题
        self.create_title_section(main_frame)
        
        # 创建文件选择
        self.create_file_section(main_frame)
        
        # 创建设置区域
        self.create_settings_section(main_frame)
        
        # 创建按钮区域
        self.create_buttons_section(main_frame)
        
        # 创建结果区域
        self.create_results_section(main_frame)
        
        # 创建状态栏
        self.create_status_bar()

    def create_title_section(self, parent):
        """创建标题区域"""
        title_frame = ttk.Frame(parent)
        title_frame.pack(fill="x", pady=(0, 20))

        # # 创建带图标的标题
        # title_with_icon = self.create_title_with_icon(title_frame)
        # title_with_icon.pack(anchor="w", pady=(0, 10))
        
        # # 应用标题
        # title_label = ttk.Label(
        #     title_frame,
        #     text=f"📊 {Config.APP_NAME}",
        #     font=('Segoe UI', 18, 'bold'),
        #     foreground=self.widgets_manager.colors.get('primary', '#0078D7')
        # )
        # title_label.pack(anchor="w", pady=(0, 5))

#################### 新添加源代码 ####################
        # 第一行：Logo和主标题
        title_row = ttk.Frame(title_frame)
        title_row.pack(anchor="w", pady=(0, 5))
        
        # 获取Logo配置
        logo_config = self.get_title_logo_config()
        logo_path = logo_config.get('title_logo')
        fallback_text = logo_config.get('fallback_text', '📊')
        
        # 尝试加载Logo图片
        logo_image = self.load_logo_image(logo_path, size=(25, 25))
        
        if logo_image:
            self.title_logo_image = logo_image  # 保存引用
            logo_label = ttk.Label(title_row, image=logo_image)
            logo_label.pack(side="left", padx=(0, 12))
            self.title_logo_widget = logo_label
        else:
            # 使用备用文本图标
            logo_label = ttk.Label(title_row, 
                                  text=fallback_text, 
                                  font=('Segoe UI', 24))
            logo_label.pack(side="left", padx=(0, 12))
            self.title_logo_widget = logo_label
        
        # 主标题
        title_label = ttk.Label(
            title_row,
            text=f"{Config.APP_NAME}",
            font=('Segoe UI', 20, 'bold'),
            foreground=self.widgets_manager.colors.get('primary', '#0078D7')
        )
        title_label.pack(side="left")
#################### 新添加源代码 ####################
        
    ### 源代码无变更 ###
        # 版本信息和主题显示
        theme_status = self.theme_manager.get_theme_status()
        self.version_label = ttk.Label(
            title_frame,
            text=f"版本 {Config.VERSION} | 作者: {Config.AUTHOR} | 主题: {theme_status}",
            font=('Segoe UI', 10),
            foreground="gray"
        )
        self.version_label.pack(anchor="w", pady=(0, 10))
        
        # 时间显示
        self.current_time_label = ttk.Label(
            title_frame,
            text="",
            font=('Segoe UI', 9)
        )
        self.current_time_label.pack(anchor="w")
    ### 源代码无变更 ###

        # 这个返回是标题生成的返回
        return title_frame

    # def create_title_with_icon(self, parent):
    #     """创建带图标的标题"""
    #     # 创建容器
    #     title_container = ttk.Frame(parent)
        
    #     # 尝试加载图标
    #     icon_loaded = False
        
    #     # 方法1: 尝试加载PNG图标
    #     try:
    #         from PIL import Image, ImageTk
    #         icon_path = Config.TITLE_LOGO
    #         if Path(icon_path).exists():
    #             # 加载并调整大小
    #             img = Image.open(icon_path)
    #             img = img.resize((20, 20), Image.Resampling.LANCZOS)
    #             self.title_icon = ImageTk.PhotoImage(img)
                
    #             # 创建图标标签
    #             icon_label = ttk.Label(title_container, image=self.title_icon)
    #             icon_label.pack(side="left", padx=(0, 10))
    #             icon_loaded = True
    #     except Exception as e:
    #         print(f"Failed to load PNG icon: {e}")
        
    #     # 方法2: 如果没有图标，使用文本图标
    #     if not icon_loaded:
    #         icon_label = ttk.Label(title_container, 
    #                             text="📊", 
    #                             font=('Segoe UI', 24))
    #         icon_label.pack(side="left", padx=(0, 10))
        
    #     # 标题文本
    #     title_text = f"{Config.APP_NAME}"
    #     title_label = ttk.Label(
    #         title_container,
    #         text=title_text,
    #         font=('Segoe UI', 18, 'bold'),
    #         foreground=self.widgets_manager.colors.get('primary', '#0078D7')
    #     )
    #     title_label.pack(side="left")
        
        return title_container
    
#################### 新添加源代码 ####################
    def load_logo_image(self, logo_path, size=(25, 25)):
        """加载Logo图片"""
        try:
            # 检查文件是否存在
            if not logo_path or not Path(logo_path).exists():
                return None
            
            # 尝试使用PIL加载
            try:
                from PIL import Image, ImageTk
                img = Image.open(logo_path)
                img = img.resize(size, Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(img)
            except ImportError:
                # 如果没有PIL，尝试使用tkinter直接加载（仅限PNG）
                if logo_path.endswith('.png'):
                    return tk.PhotoImage(file=logo_path)
                return None
                
        except Exception as e:
            print(f"加载Logo图片失败: {e}")
            return None
    
    def update_title_logo(self):
        """更新标题Logo（切换主题时调用）"""
        # 获取新主题的Logo配置
        logo_config = self.get_title_logo_config()
        logo_path = logo_config.get('title_logo')
        fallback_text = logo_config.get('fallback_text', '📊')
        
        # 尝试加载新的Logo图片
        new_logo_image = self.load_logo_image(logo_path, size=(25, 25))
        
        if new_logo_image:
            # 更新图片
            self.title_logo_widget.config(image=new_logo_image)
            self.title_logo_widget.image = new_logo_image  # 保持引用
            self.title_logo_image = new_logo_image
        else:
            # 更新文本图标
            self.title_logo_widget.config(text=fallback_text, image='')
        
        # 更新窗口图标
        self.set_window_icon()
#################### 新添加源代码 ####################

    def create_file_section(self, parent):
        """创建文件选择区域"""
        file_frame = ttk.Labelframe(parent, text="📁 文件选择", padding="15")
        file_frame.pack(fill="x", pady=(0, 15))
        
        # 文件输入框和按钮
        input_frame = ttk.Frame(file_frame)
        input_frame.pack(fill="x", pady=(0, 10))
        
        # 文件输入框
        file_entry = ttk.Entry(
            input_frame,
            textvariable=self.file_path,
            font=('Segoe UI', 10)
        )
        file_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        # 浏览按钮
        browse_btn = ttk.Button(
            input_frame,
            text="📂 浏览",
            command=self.browse_file,
            bootstyle="primary",
            width=10
        )
        browse_btn.pack(side="right")
        
        # 文件信息标签
        self.file_info_label = ttk.Label(
            file_frame,
            text="请选择Telegram导出的JSON文件",
            font=('Segoe UI', 9),
            foreground="gray"
        )
        self.file_info_label.pack(anchor="w")
    
    def create_settings_section(self, parent):
        """创建设置区域"""
        settings_frame = ttk.Labelframe(parent, text="⚙️ 设置", padding="15")
        settings_frame.pack(fill="x", pady=(0, 15))
        
        # 时间设置
        self.create_time_settings(settings_frame)
        
        # 添加分隔线
        ttk.Separator(settings_frame, orient="horizontal").pack(fill="x", pady=15)
        
        # 长度设置
        self.create_length_settings(settings_frame)
    
    def create_time_settings(self, parent):
        """创建时间设置"""
        # 预设按钮
        preset_frame = ttk.Frame(parent)
        preset_frame.pack(fill="x", pady=(0, 15))
        
        ttk.Label(preset_frame, text="快速设置:", 
                 font=('Segoe UI', 10)).pack(side="left", padx=(0, 10))
        
        presets = [
            ("今天", 'today'),
            ("昨天", 'yesterday'),
            ("前天", 'day_before_yesterday'),
            ("最近3天", 'last_3_days'),
            ("最近7天", 'last_7_days')
        ]
        
        for text, preset in presets:
            btn = ttk.Button(
                preset_frame,
                text=text,
                command=lambda p=preset: self.set_time_preset(p),
                bootstyle="light",
                width=8
            )
            btn.pack(side="left", padx=(0, 5))
        
        # 时间输入区域
        time_input_frame = ttk.Frame(parent)
        time_input_frame.pack(fill="x")
        
        # 开始时间
        ttk.Label(time_input_frame, text="开始日期:", 
                 font=('Segoe UI', 10)).grid(row=0, column=0, padx=(0, 10), pady=5, sticky="w")
        
        self.start_date_entry = ttk.Entry(
            time_input_frame,
            textvariable=self.start_date,
            width=15,
            font=('Segoe UI', 10)
        )
        self.start_date_entry.grid(row=0, column=1, pady=5, sticky="w")
        
        ttk.Label(time_input_frame, text="时间:", 
                 font=('Segoe UI', 10)).grid(row=0, column=2, padx=(20, 10), pady=5, sticky="w")
        
        ttk.Label(time_input_frame,
                 text=Config.FIXED_START_TIME,
                 font=('Segoe UI', 10, 'bold')).grid(row=0, column=3, pady=5, sticky="w")
        
        # 结束时间
        ttk.Label(time_input_frame, text="结束日期:", 
                 font=('Segoe UI', 10)).grid(row=1, column=0, padx=(0, 10), pady=5, sticky="w")
        
        self.end_date_entry = ttk.Entry(
            time_input_frame,
            textvariable=self.end_date,
            width=15,
            font=('Segoe UI', 10)
        )
        self.end_date_entry.grid(row=1, column=1, pady=5, sticky="w")
        
        ttk.Label(time_input_frame, text="时间:", 
                 font=('Segoe UI', 10)).grid(row=1, column=2, padx=(20, 10), pady=5, sticky="w")
        
        ttk.Label(time_input_frame,
                 text=Config.FIXED_END_TIME,
                 font=('Segoe UI', 10, 'bold')).grid(row=1, column=3, pady=5, sticky="w")
        
        # 当前日期按钮
        current_date_btn = ttk.Button(
            time_input_frame,
            text="📅 使用当前日期",
            command=self.set_current_date,
            bootstyle="outline",
            width=15
        )
        current_date_btn.grid(row=1, column=4, padx=(20, 0), pady=5, sticky="w")
    
    def create_length_settings(self, parent):
        """创建长度设置"""
        length_frame = ttk.Frame(parent)
        length_frame.pack(fill="x")
        
        ttk.Label(length_frame, text="最小文本长度:", 
                 font=('Segoe UI', 10)).pack(side="left", padx=(0, 10))
        
        # Spinbox
        self.length_spinbox = ttk.Spinbox(
            length_frame,
            from_=1,
            to=1000,
            textvariable=self.min_length,
            width=10,
            font=('Segoe UI', 10)
        )
        self.length_spinbox.pack(side="left", padx=(0, 20))
        
        # 预设按钮
        length_btn_frame = ttk.Frame(length_frame)
        length_btn_frame.pack(side="left")
        
        for length in [50, 100, 200, 500]:
            btn = ttk.Button(
                length_btn_frame,
                text=f"{length}字",
                command=lambda l=length: self.min_length.set(l),
                bootstyle="light",
                width=6
            )
            btn.pack(side="left", padx=(0, 5))
    
    def create_buttons_section(self, parent):
        """创建按钮区域"""
        buttons_frame = ttk.Labelframe(parent, text="🚀 操作", padding="15")
        buttons_frame.pack(fill="x", pady=(0, 15))
        
        # 创建按钮配置
        button_configs = [
            {
                "key": "start", 
                "text": "📊 开始统计", 
                "command": self.count_messages,
                "button_type": "start_button"
            },
            {
                "key": "clear", 
                "text": "🧹 清空结果", 
                "command": self.clear_results,
                "button_type": "clear_button"
            },
            {
                "key": "theme", 
                "text": "🎨 切换主题", 
                "command": self.toggle_theme,
                "button_type": "theme_button"
            },
            {
                "key": "export", 
                "text": "📤 导出结果", 
                "command": self.export_results,
                "button_type": "export_button"
            },
            {
                "key": "help", 
                "text": "ℹ️ 使用帮助", 
                "command": self.show_help,
                "button_type": "help_button"
            },
            {
                "key": "exit", 
                "text": "❌ 退出程序", 
                "command": self.root.quit,
                "button_type": "exit_button"
            },
        ]

        # 根据主题确定按钮颜色
        if self.theme_manager.is_dark_mode:
            # 深色主题颜色映射
            style_map = {
                "start_button": "success",    # 绿色
                "clear_button": "light",      # 浅色
                "theme_button": "warning",    # 黄色
                "export_button": "info",      # 青色
                "help_button": "secondary",   # 灰色
                "exit_button": "danger",      # 红色
            }
        else:
            # 浅色主题颜色映射
            style_map = {
                "start_button": "primary",    # 蓝色
                "clear_button": "dark",       # 深色
                "theme_button": "warning",    # 黄色
                "export_button": "info",      # 青色
                "help_button": "secondary",   # 灰色
                "exit_button": "danger",      # 红色
            }

        # 创建第一行按钮容器
        main_buttons_frame = ttk.Frame(buttons_frame)
        main_buttons_frame.pack()
        
        # 遍历按钮配置，每3个按钮换一行
        for i, config in enumerate(button_configs):
            if i % 3 == 0 and i != 0:
                # 每3个按钮换一行
                main_buttons_frame = ttk.Frame(buttons_frame)
                main_buttons_frame.pack()
            
            # 获取按钮样式
            style = style_map.get(config["button_type"], "secondary")
            
            # 创建按钮
            btn = ttk.Button(
                main_buttons_frame,
                text=config["text"],
                command=config["command"],
                bootstyle=f"{style}-outline",  # 使用-outline样式有圆角效果
                width=15,
                padding=(12, 6)  # 增加内边距让按钮更大
            )
            btn.pack(side="left", padx=5, pady=5)
            
            # 存储按钮引用到字典中
            self.buttons[config["key"]] = btn
        
        # 进度条
        self.progress_bar = ttk.Progressbar(
            buttons_frame,
            variable=self.progress_value,
            bootstyle="success-striped",
            maximum=100
        )
        self.progress_bar.pack(fill="x", pady=(10, 0))

    def update_button_colors(self):
        """更新按钮颜色（切换主题后调用）"""
        if not hasattr(self, 'buttons') or not self.buttons:
            return  # 如果按钮字典不存在或为空，直接返回
        
        # 根据新主题重新确定按钮颜色映射
        if self.theme_manager.is_dark_mode:
            # 深色主题颜色映射
            style_map = {
                "start_button": "success",    # 绿色
                "clear_button": "light",      # 浅色
                "theme_button": "warning",    # 黄色
                "export_button": "info",      # 青色
                "help_button": "secondary",   # 灰色
                "exit_button": "danger",      # 红色
            }
        else:
            # 浅色主题颜色映射
            style_map = {
                "start_button": "primary",    # 蓝色
                "clear_button": "dark",       # 深色
                "theme_button": "success",    # 黄色
                "export_button": "info",      # 青色
                "help_button": "secondary",   # 灰色
                "exit_button": "danger",      # 红色
            }
        
        # 按钮类型到key的映射
        button_type_to_key = {
            "start_button": "start",
            "clear_button": "clear", 
            "theme_button": "theme",
            "export_button": "export",
            "help_button": "help",
            "exit_button": "exit"
        }
        
        # 更新每个按钮的颜色
        for button_type, key in button_type_to_key.items():
            if key in self.buttons:
                try:
                    style = style_map.get(button_type, "secondary")
                    self.buttons[key].configure(bootstyle=f"{style}-outline")
                except Exception as e:
                    print(f"更新按钮 {key} 颜色失败: {e}")
        
        # 更新主题标签颜色和文本
        try:
            theme_status = self.theme_manager.get_theme_status()
            self.version_label.config(
                text=f"版本 {Config.VERSION} | 作者: {Config.AUTHOR} | 主题: {theme_status}")
        except Exception as e:
            print(f"更新主题标签失败: {e}")
    
    def create_results_section(self, parent):
        """创建结果区域"""
        results_frame = ttk.Labelframe(parent, text="📈 统计结果", padding="10")
        results_frame.pack(fill="both", expand=True)
        
        # 创建结果文本框
        text_frame = ttk.Frame(results_frame)
        text_frame.pack(fill="both", expand=True)
        
        self.result_text = tk.Text(
            text_frame,
            font=('Consolas', 10),
            relief='solid',
            borderwidth=1,
            padx=10,
            pady=10,
            wrap='word'
        )
        self.result_text.pack(side="left", fill="both", expand=True)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(text_frame, bootstyle="round")
        scrollbar.pack(side="right", fill="y")
        self.result_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.result_text.yview)
        
        # 配置文本标签
        self.result_text.tag_configure("title", font=('Segoe UI', 14, 'bold'))
        self.result_text.tag_configure("subtitle", font=('Segoe UI', 12))
        self.result_text.tag_configure("success", foreground="green")
        self.result_text.tag_configure("warning", foreground="orange")
        self.result_text.tag_configure("error", foreground="red")
        self.result_text.tag_configure("highlight", font=('Consolas', 11, 'bold'))
    
    def create_status_bar(self):
        """创建状态栏"""
        self.status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            font=('Segoe UI', 9),
            relief="sunken",
            anchor="w"
        )
        self.status_bar.pack(side="bottom", fill="x")
    
    # 以下是其他方法，保持不变...
    def browse_file(self):
        """浏览文件"""
        file_path = filedialog.askopenfilename(
            title="选择 Telegram 导出的 JSON 文件",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if file_path:
            self.file_path.set(file_path)
            filename = Path(file_path).name
            
            # 更新文件信息
            self.file_info_label.config(
                text=f"📄 已选择: {filename}",
                foreground="green"
            )
            
            self.status_var.set(f"已选择文件: {filename}")
            
            # 自动设置日期
            try:
                file_mtime = datetime.fromtimestamp(Path(file_path).stat().st_mtime)
                self.start_date.set((file_mtime - timedelta(days=1)).strftime("%Y-%m-%d"))
                self.end_date.set(file_mtime.strftime("%Y-%m-%d"))
                self.status_var.set("已根据文件时间自动设置日期范围")
            except:
                pass
    
    def set_time_preset(self, preset):
        """设置时间预设"""
        self.time_utils.set_time_preset(preset, self.start_date, self.end_date)
        
        # 显示反馈
        preset_names = {
            'today': '今天',
            'yesterday': '昨天',
            'day_before_yesterday': '前天',
            'last_3_days': '最近3天',
            'last_7_days': '最近7天'
        }
        self.status_var.set(f"已设置日期: {preset_names.get(preset, preset)}")
    
    def set_current_date(self):
        """设置当前日期"""
        now = datetime.now()
        self.start_date.set((now - timedelta(days=1)).strftime("%Y-%m-%d"))
        self.end_date.set(now.strftime("%Y-%m-%d"))
        self.status_var.set("已设置日期为昨天到今天")
    
    def toggle_theme(self):
        try:
            """切换主题"""
            is_now_dark = self.theme_manager.toggle_dark_light()
#################### 新添加源代码 ####################
            # 更新标题Logo
            self.update_title_logo()
#################### 新添加源代码 ####################
            # 更新按钮颜色
            self.update_button_colors()

            # 更新主题管理器颜色
            self.widgets_manager.update_widget_colors()

            # 更新状态
            self.theme_status = "深色" if is_now_dark else "浅色"
            self.status_var.set(f"已切换主题")

        except Exception as e:
            self.status_var.set(f"切换主题失败: {str(e)}")
            print(f"切换主题时出错: {e}")
    
    def update_time_display(self):
        """更新时间显示"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.current_time_label.config(text=f"🕐 当前时间: {current_time}")
        self.root.after(1000, self.update_time_display)
    
    def count_messages(self):
        """统计消息"""
        # 获取输入参数
        json_file = self.file_path.get()
        min_length = self.min_length.get()
        start_date_str = self.start_date.get().strip()
        end_date_str = self.end_date.get().strip()
        
        # 验证输入
        if not self.validate_inputs(json_file, start_date_str, end_date_str):
            return
        
        # 更新状态和进度条
        self.status_var.set("正在统计消息...")
        self.progress_value.set(10)
        # self.count_btn.config(state="disabled")
        self.root.update()
        
        try:
            # 解析时间
            start_time_str = f"{start_date_str} {Config.FIXED_START_TIME}"
            end_time_str = f"{end_date_str} {Config.FIXED_END_TIME}"
            
            start_datetime = datetime.strptime(start_time_str, "%Y-%m-%d %H:%M:%S")
            end_datetime = datetime.strptime(end_time_str, "%Y-%m-%d %H:%M:%S")
            
            # 更新进度
            self.progress_value.set(30)
            
            # 调整跨天逻辑
            if end_datetime <= start_datetime:
                end_datetime = end_datetime + timedelta(days=1)
                self.end_date.set(end_datetime.strftime("%Y-%m-%d"))
            
            # 执行统计
            self.progress_value.set(50)
            stats = self.message_counter.count_messages(json_file, start_datetime, end_datetime, min_length)
            
            # 更新进度
            self.progress_value.set(80)
            
            # 显示结果
            self.display_results(stats, start_time_str, end_time_str, min_length)
            
            # 完成进度
            self.progress_value.set(100)
            self.status_var.set(f"统计完成! 共找到 {stats['long_messages']} 条超长消息")
            
        except Exception as e:
            messagebox.showerror("错误", f"统计过程中出现错误:\n{str(e)}")
            self.status_var.set("统计失败")
            self.progress_value.set(0)
            
        finally:
            # self.count_btn.config(state="normal")
            # 重置进度条
            self.root.after(2000, lambda: self.progress_value.set(0))
    
    def validate_inputs(self, json_file, start_date, end_date):
        """验证输入"""
        if not json_file:
            messagebox.showerror("错误", "请选择 JSON 文件！")
            return False
        
        if not Path(json_file).exists():
            messagebox.showerror("错误", f"文件不存在: {json_file}")
            return False
        
        if not start_date:
            messagebox.showerror("错误", "请设置开始日期！")
            return False
        
        if not end_date:
            messagebox.showerror("错误", "请设置结束日期！")
            return False
        
        return True
    
    def display_results(self, stats, start_time, end_time, min_length):
        """显示统计结果"""
        self.result_text.delete(1.0, tk.END)
        
        # 创建美观的结果展示
        result_text = self.message_counter.format_results(stats, start_time, end_time, min_length)
        
        # 插入并格式化
        lines = result_text.split('\n')
        for i, line in enumerate(lines):
            if "TELEGRAM 超长信息统计结果" in line:
                self.result_text.insert(tk.END, line + '\n', "title")
            elif "统计参数:" in line or "统计结果:" in line or "数据时间范围:" in line:
                self.result_text.insert(tk.END, line + '\n', "subtitle")
            elif "长信息数:" in line:
                self.result_text.insert(tk.END, line + '\n', ("subtitle", "success"))
            elif "总消息数:" in line:
                self.result_text.insert(tk.END, line + '\n', ("subtitle", "highlight"))
            else:
                self.result_text.insert(tk.END, line + '\n')
        
        # 添加装饰线
        # self.result_text.insert(tk.END, "\n" + "✨" * 30 + "\n")
        
        # 添加统计摘要
        # if stats['total_messages'] > 0:
        #     percentage = (stats['long_messages'] / stats['total_messages']) * 100
        #     summary = f"\n📊 统计摘要:\n"
        #     summary += f"   • 超长消息占比: {percentage:.2f}%\n"
        #     summary += f"   • 平均每 {int(100/percentage) if percentage > 0 else 'N/A'} 条消息中有1条超长消息\n"
        #     summary += f"   • 最长消息长度: {stats['longest_length']:,} 字符\n"
            
        #     self.result_text.insert(tk.END, summary, "highlight")
    
    def export_results(self):
        """导出结果"""
        content = self.result_text.get(1.0, tk.END).strip()
        if not content:
            messagebox.showwarning("提示", "没有可导出的内容")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.status_var.set(f"结果已导出到: {Path(file_path).name}")
                messagebox.showinfo("成功", "结果导出成功！")
            except Exception as e:
                messagebox.showerror("错误", f"导出失败: {str(e)}")
    
    def show_help(self):
        """显示帮助"""
        help_text = """
        📖 Telegram 超长信息统计工具 - 使用帮助
        
        1. 文件选择
           • 点击"浏览"按钮选择Telegram导出的JSON文件
           • 支持标准Telegram导出格式
        
        2. 时间设置
           • 使用预设按钮快速选择时间范围
           • 时间固定为: 开始10:00:00, 结束01:00:00
           • 支持手动输入日期(格式: YYYY-MM-DD)
        
        3. 长度设置
           • 设置最小文本长度，小于此长度的消息将被排除
           • 可以使用预设按钮快速设置常用长度
        
        4. 操作说明
           • 开始统计: 执行消息统计
           • 清空结果: 清除结果显示
           • 导出结果: 将统计结果保存为文本文件
           • 切换主题: 切换深浅色主题
        
        5. 结果显示
           • 显示总消息数和超长信息数
           • 显示统计参数和时间范围
           • 高亮显示关键数据
        """
        
        help_window = tk.Toplevel(self.root)
        help_window.title("使用帮助")
        help_window.geometry("500x500")
        help_window.resizable(False, False)
        
        # 居中显示
        help_window.transient(self.root)
        help_window.grab_set()
        
        # 帮助内容
        text_widget = tk.Text(help_window, wrap="word", padx=20, pady=20, 
                             font=('Segoe UI', 10), relief="flat")
        text_widget.pack(fill="both", expand=True)
        text_widget.insert(1.0, help_text)
        text_widget.config(state="disabled")
        
        # 关闭按钮
        close_btn = ttk.Button(help_window, text="关闭", 
                              command=help_window.destroy, 
                              bootstyle="primary")
        close_btn.pack(pady=10)
    
    def clear_results(self):
        """清空结果"""
        self.result_text.delete(1.0, tk.END)
        self.progress_value.set(0)
        self.status_var.set("已清空结果")