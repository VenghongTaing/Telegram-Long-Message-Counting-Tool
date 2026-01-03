#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram消息统计工具 - 启动器
双击此文件运行程序
"""

import os
import sys
import platform
import traceback

# 如果是Windows且被pythonw.exe调用，重定向输出
if sys.executable.endswith('pythonw.exe'):
    # 重定向标准输出和错误输出到空设备
    sys.stdout = open(os.devnull, 'w')
    sys.stderr = open(os.devnull, 'w')

def setup_environment():
    """设置运行环境"""
    # 获取当前文件所在目录
    if getattr(sys, 'frozen', False):
        # 如果是打包后的可执行文件
        base_dir = sys._MEIPASS
    else:
        # 如果是脚本文件
        base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 添加模块目录到Python路径
    module_dir = os.path.join(base_dir, 'telegram_message_counter')
    if os.path.exists(module_dir) and module_dir not in sys.path:
        sys.path.insert(0, module_dir)
    
    # 添加当前目录到Python路径
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)
    
    # 设置工作目录
    os.chdir(base_dir)
    
    return base_dir

def detect_windows_theme():
    """检测Windows系统主题"""
    if platform.system() != 'Windows':
        return False
    
    try:
        import winreg
        # 打开注册表键
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, 
            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
        )
        
        try:
            # 读取AppsUseLightTheme值
            value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
        except FileNotFoundError:
            # 如果键不存在，可能是旧版Windows
            value = 1  # 默认浅色模式
        
        winreg.CloseKey(key)
        
        # 0 = 深色模式, 1 = 浅色模式
        return value == 0
        
    except Exception:
        # 如果无法检测，默认使用浅色模式
        return False

def load_windows_titlebar_fixer():
    """加载Windows标题栏修复工具"""
    if platform.system() != 'Windows':
        return None
    
    try:
        # 尝试从当前目录导入
        from windows_titlebar_fixer import WindowsTitleBarFixer, fix_windows_titlebar
        return WindowsTitleBarFixer, fix_windows_titlebar
    except ImportError:
        # 如果文件不存在，创建内联版本
        print("警告: windows_titlebar_fixer.py 未找到，使用简化版本")
        return create_simple_fixer()

def create_simple_fixer():
    """创建简化的标题栏修复器"""
    class SimpleTitleBarFixer:
        @staticmethod
        def apply_dark_titlebar(tk_window):
            try:
                import ctypes
                from ctypes import wintypes
                
                # 获取窗口句柄
                hwnd = ctypes.windll.user32.GetParent(tk_window.winfo_id())
                if not hwnd:
                    return False, "无法获取窗口句柄"
                
                # 尝试多种DWM API常量
                dwmapi = ctypes.WinDLL('dwmapi')
                constants_to_try = [20, 19, 26, 38, 34]
                
                for constant in constants_to_try:
                    try:
                        value = wintypes.BOOL(True)
                        result = dwmapi.DwmSetWindowAttribute(
                            wintypes.HWND(hwnd),
                            constant,
                            ctypes.byref(value),
                            ctypes.sizeof(value)
                        )
                        if result == 0:
                            return True, f"使用常量 {constant} 成功"
                    except:
                        continue
                
                # 备用方案：设置窗口背景
                try:
                    tk_window.configure(bg='#1e1e1e')
                    return True, "设置深色窗口背景"
                except:
                    return False, "所有方法都失败"
                    
            except Exception as e:
                return False, f"错误: {str(e)}"
    
    def simple_fix_windows_titlebar(tk_window):
        fixer = SimpleTitleBarFixer()
        return fixer.apply_dark_titlebar(tk_window)
    
    return SimpleTitleBarFixer, simple_fix_windows_titlebar

def run_gui_mode():
    """运行GUI模式"""
    try:
        import ttkbootstrap as ttk
        from gui_app import LongMessageCounterGUI
        
        # 检测系统主题
        is_dark_theme = False
        if platform.system() == 'Windows':
            is_dark_theme = detect_windows_theme()
            print(f"检测到系统主题: {'深色' if is_dark_theme else '浅色'}")
        
        # 根据系统主题选择初始主题
        if is_dark_theme:
            initial_theme = 'darkly'
            print(f"使用ttkbootstrap主题: {initial_theme}")
        else:
            initial_theme = 'morph'
            print(f"使用ttkbootstrap主题: {initial_theme}")
        
        # 创建主窗口
        root = ttk.Window(themename=initial_theme)
        
        # 如果是Windows深色主题，尝试修复标题栏
        if platform.system() == 'Windows' and is_dark_theme:
            try:
                # 加载标题栏修复工具
                FixerClass, fix_function = load_windows_titlebar_fixer()
                
                if fix_function:
                    print("正在应用深色标题栏...")
                    success, message = fix_function(root)
                    
                    if success:
                        print(f"✅ 深色标题栏应用成功: {message}")
                    else:
                        print(f"⚠️  深色标题栏应用失败: {message}")
                        print("将使用默认标题栏，但应用内部仍为深色主题")
                else:
                    print("⚠️  无法加载标题栏修复工具")
                    
            except Exception as e:
                print(f"⚠️  应用深色标题栏时出错: {e}")
                print("将使用默认标题栏")
        
        # 创建应用程序
        app = LongMessageCounterGUI(root)
        
        # 运行主循环
        root.mainloop()
        
        return True
        
    except ImportError as e:
        # 显示友好的错误信息
        show_error_dialog(f"缺少必要的模块: {str(e)}\n\n请安装依赖：\npip install ttkbootstrap")
        return False
        
    except Exception as e:
        show_error_dialog(f"程序启动失败：\n\n{str(e)}")
        traceback.print_exc()
        return False

def show_error_dialog(message):
    """显示错误对话框"""
    try:
        import tkinter as tk
        from tkinter import messagebox
        
        # 创建临时窗口
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        
        # 显示错误信息
        messagebox.showerror("启动错误", message)
        
        # 销毁窗口
        root.destroy()
        
    except:
        # 如果tkinter也失败，就什么也不做
        pass

def main():
    """主函数"""
    try:
        # 设置环境
        base_dir = setup_environment()
        
        # 检查依赖
        try:
            import ttkbootstrap
        except ImportError:
            try:
                import subprocess
                import sys
                
                print("正在安装ttkbootstrap...")
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", 
                    "ttkbootstrap", 
                    "--quiet", 
                    "--disable-pip-version-check"
                ])
                print("ttkbootstrap安装完成")
            except Exception as e:
                show_error_dialog(f"无法安装必要的依赖库: {e}\n\n请手动运行：\npip install ttkbootstrap")
                return
        
        # 运行GUI模式
        run_gui_mode()
        
    except Exception as e:
        # 捕获所有异常，避免程序崩溃时显示错误信息
        traceback.print_exc()
        show_error_dialog(f"程序运行时发生错误：\n\n{str(e)}")

if __name__ == "__main__":
    main()