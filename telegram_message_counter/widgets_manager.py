#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from config import Config
from theme_manager import ThemeManager

class WidgetsManager:
    """界面组件管理器 - 使用ttkbootstrap"""
    
    def __init__(self, root, theme_manager):
        self.root = root
        self.theme_manager = ThemeManager()
        self.style = theme_manager.create_style(root)
        self.colors = self.theme_manager.get_theme_colors()
        
    def setup_styles(self):
        """设置自定义样式 - 修复ttkbootstrap兼容性"""
        try:
            # 创建圆角按钮样式 - 使用更兼容的方式
            self.style.configure('Primary.TButton',
                               padding=(10, 6),
                               font=('Segoe UI', 10))
            
            self.style.configure('Secondary.TButton',
                               padding=(10, 6),
                               font=('Segoe UI', 10))
            
            self.style.configure('Success.TButton',
                               padding=(10, 6),
                               font=('Segoe UI', 10))
            
            self.style.configure('Warning.TButton',
                               padding=(10, 6),
                               font=('Segoe UI', 10))
            
            self.style.configure('Danger.TButton',
                               padding=(10, 6),
                               font=('Segoe UI', 10))
            
            # 使用标准样式名称，避免自定义样式名
            self.style.configure('TLabelframe',
                               relief='solid',
                               borderwidth=1)
            
            self.style.configure('TLabelframe.Label',
                               font=('Segoe UI', 10))
            
            # 输入框样式
            self.style.configure('TEntry',
                               padding=5)
            
            self.style.configure('TSpinbox',
                               padding=5)
            
            # 进度条样式
            self.style.configure('Horizontal.TProgressbar',
                               thickness=5)
            
        except Exception as e:
            print(f"样式设置警告: {e}")
            # 使用基本样式
            pass
    
    def create_card_frame(self, parent, text="", **kwargs):
        """创建卡片式框架 - 使用标准Labelframe"""
        # 添加一些内边距和边框来模拟卡片效果
        card = ttk.Labelframe(parent, text=text, **kwargs)
        return card
    
    def create_styled_frame(self, parent, **kwargs):
        """创建有样式的框架"""
        frame = ttk.Frame(parent, **kwargs)
        return frame
    
    def create_primary_button(self, parent, text, command, **kwargs):
        """创建主要按钮"""
        btn = ttk.Button(parent, text=text, command=command,
                        style='Primary.TButton',
                        bootstyle="primary",
                        **kwargs)
        return btn
    
    def create_secondary_button(self, parent, text, command, **kwargs):
        """创建次要按钮"""
        btn = ttk.Button(parent, text=text, command=command,
                        style='Secondary.TButton',
                        bootstyle="secondary",
                        **kwargs)
        return btn
    
    def create_success_button(self, parent, text, command, **kwargs):
        """创建成功按钮"""
        btn = ttk.Button(parent, text=text, command=command,
                        style='Success.TButton',
                        bootstyle="success",
                        **kwargs)
        return btn
    
    def create_warning_button(self, parent, text, command, **kwargs):
        """创建警告按钮"""
        btn = ttk.Button(parent, text=text, command=command,
                        style='Warning.TButton',
                        bootstyle="warning",
                        **kwargs)
        return btn
    
    def create_danger_button(self, parent, text, command, **kwargs):
        """创建危险按钮"""
        btn = ttk.Button(parent, text=text, command=command,
                        style='Danger.TButton',
                        bootstyle="danger",
                        **kwargs)
        return btn
    
    def create_rounded_entry(self, parent, textvariable=None, **kwargs):
        """创建圆角输入框"""
        entry = ttk.Entry(parent, textvariable=textvariable,
                         **kwargs)
        return entry
    
    def create_rounded_spinbox(self, parent, from_, to, textvariable=None, **kwargs):
        """创建圆角Spinbox"""
        spinbox = ttk.Spinbox(parent, from_=from_, to=to,
                             textvariable=textvariable,
                             **kwargs)
        return spinbox
    
    def create_status_bar(self, parent, textvariable=None):
        """创建状态栏"""
        status = ttk.Label(parent, textvariable=textvariable,
                          font=('Segoe UI', 9),
                          background=self.colors.get('light', '#f8f9fa'),
                          foreground=self.colors.get('dark', '#343a40'),
                          anchor='w')
        return status
    
    def create_title_label(self, parent, text, **kwargs):
        """创建标题标签"""
        label = ttk.Label(parent, text=text,
                         font=('Segoe UI', 16, 'bold'),
                         foreground=self.colors.get('primary', '#0078D7'),
                         **kwargs)
        return label
    
    def create_subtitle_label(self, parent, text, **kwargs):
        """创建副标题标签"""
        label = ttk.Label(parent, text=text,
                         font=('Segoe UI', 12),
                         foreground=self.colors.get('secondary', '#6c757d'),
                         **kwargs)
        return label
    
    def create_text_widget(self, parent, **kwargs):
        """创建文本框"""
        text = tk.Text(parent,
                      font=('Consolas', 10),
                      relief='solid',
                      borderwidth=1,
                      padx=10,
                      pady=10,
                      wrap='word',
                      **kwargs)
        return text
    
    def create_scrollbar(self, parent, widget):
        """创建滚动条"""
        scrollbar = ttk.Scrollbar(parent, bootstyle="round")
        scrollbar.pack(side="right", fill="y")
        widget.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=widget.yview)
        return scrollbar
    
    def create_icon_label(self, parent, icon_text, **kwargs):
        """创建图标标签"""
        label = ttk.Label(parent, text=icon_text,
                         font=('Segoe UI Symbol', 14),
                         **kwargs)
        return label
    
    def create_progress_bar(self, parent, **kwargs):
        """创建进度条"""
        progress = ttk.Progressbar(parent,
                                  bootstyle="success-striped",
                                  maximum=100,
                                  **kwargs)
        return progress
    
    def create_separator(self, parent, orient="horizontal"):
        """创建分隔线"""
        sep = ttk.Separator(parent, orient=orient)
        return sep
    
    def create_modern_entry(self, parent, placeholder="", textvariable=None):
        """创建现代化输入框"""
        frame = ttk.Frame(parent)
        
        if placeholder and not textvariable.get():
            entry = ttk.Entry(frame, textvariable=textvariable)
            entry.insert(0, placeholder)
            entry.config(foreground="gray")
            
            def on_focus_in(event):
                if entry.get() == placeholder:
                    entry.delete(0, tk.END)
                    entry.config(foreground="black")
            
            def on_focus_out(event):
                if not entry.get():
                    entry.insert(0, placeholder)
                    entry.config(foreground="gray")
            
            entry.bind("<FocusIn>", on_focus_in)
            entry.bind("<FocusOut>", on_focus_out)
        else:
            entry = ttk.Entry(frame, textvariable=textvariable)
        
        entry.pack(fill="x", expand=True)
        return frame, entry
    
    def update_widget_colors(self):
        """更新小部件颜色"""
        self.colors = self.theme_manager.get_theme_colors()
        # 重新设置样式
        self.setup_styles()
