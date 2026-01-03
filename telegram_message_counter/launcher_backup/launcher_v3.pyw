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
import subprocess
from pathlib import Path
import io

# 设置系统编码为UTF-8
def setup_encoding():
    """设置正确的编码"""
    if sys.platform.startswith('win'):
        # Windows系统设置UTF-8编码
        try:
            # Python 3.7+
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
            sys.stdin.reconfigure(encoding='utf-8')
        except AttributeError:
            # 旧版Python
            import io
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
            sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
        
        # 设置环境变量
        os.environ['PYTHONIOENCODING'] = 'utf-8'

# 立即设置编码
setup_encoding()

def setup_output_redirection():
    """设置输出重定向（避免编码错误）"""
    if sys.executable.endswith('pythonw.exe'):
        try:
            # 使用UTF-8编码创建空设备
            sys.stdout = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
            sys.stderr = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
        except:
            # 如果失败，使用原始方法但设置编码
            sys.stdout = open(os.devnull, 'w', encoding='utf-8')
            sys.stderr = open(os.devnull, 'w', encoding='utf-8')

# 设置输出重定向
setup_output_redirection()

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

def run_gui_mode_with_dark_titlebar():
    """运行GUI模式并尝试设置深色标题栏"""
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
        
        # 设置窗口标题和初始大小
        root.title(f"Telegram 消息统计工具")
        root.geometry("800x900")
        
        # 立即更新窗口，确保它被创建
        root.update()
        
        # 如果是Windows深色主题，尝试修复标题栏
        titlebar_fixed = False
        if platform.system() == 'Windows' and is_dark_theme:
            try:
                # 导入标题栏修复工具
                from windows_titlebar_fixer import fix_windows_titlebar
                
                print("正在应用深色标题栏...")
                success, message = fix_windows_titlebar(root)
                
                if success:
                    print(f"✅ {message}")
                    titlebar_fixed = True
                else:
                    print(f"⚠️  {message}")
                    print("将使用默认标题栏，但应用内部仍为深色主题")
                    
            except ImportError as e:
                print(f"⚠️  无法导入标题栏修复工具: {e}")
            except Exception as e:
                print(f"⚠️  应用深色标题栏时出错: {e}")
        
        # 创建应用程序
        print("正在创建应用程序界面...")
        app = LongMessageCounterGUI(root)
        
        # 如果标题栏修复失败，尝试延迟修复
        if platform.system() == 'Windows' and is_dark_theme and not titlebar_fixed:
            try:
                print("🔄 尝试延迟修复标题栏...")
                root.after(1000, lambda: try_delayed_titlebar_fix(root))
            except:
                pass
        
        # 运行主循环
        print("应用程序启动完成，进入主循环...")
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

def try_delayed_titlebar_fix(root):
    """延迟尝试修复标题栏"""
    try:
        from windows_titlebar_fixer import fix_windows_titlebar
        print("🔄 执行延迟标题栏修复...")
        success, message = fix_windows_titlebar(root)
        if success:
            print(f"✅ 延迟修复成功: {message}")
        else:
            print(f"❌ 延迟修复失败: {message}")
    except Exception as e:
        print(f"⚠️  延迟修复异常: {e}")

def show_error_dialog(message):
    """显示错误对话框"""
    try:
        import tkinter as tk
        from tkinter import messagebox

        # 确保消息是字符串
        if not isinstance(message, str):
            try:
                message = str(message)
            except:
                message = "发生未知错误"

        # 创建临时窗口
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        
        # 显示错误信息
        messagebox.showerror("启动错误", message)
        
        # 销毁窗口
        root.destroy()
        
    except Exception as e:
        # 如果显示错误也失败，尝试最简单的控制台输出
        try:
            print("错误:", str(e)[:100], file=sys.__stderr__)
        except:
            pass

def check_and_install_dependencies():
    """检查并安装依赖（静默处理）"""
    try:
        import ttkbootstrap
        return True
    except ImportError:
        try:
            import subprocess
            import sys
            
            # 静默安装
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                "ttkbootstrap", 
                "--quiet", 
                "--disable-pip-version-check"
            ])
            return True
        except Exception:
            return False

def main():
    """主函数"""
    try:
        # 设置环境
        base_dir = setup_environment()
        
        # 检查依赖
        if not check_and_install_dependencies():
            show_error_dialog("无法安装必要的依赖库。\n\n请手动运行: \npip install ttkbootstrap")
            return
        
        # 运行GUI模式
        run_gui_mode_with_dark_titlebar()
        
    except Exception as e:
        # 捕获所有异常，避免程序崩溃时显示错误信息
        traceback.print_exc()
        show_error_dialog(f"程序运行时发生错误：\n\n{str(e)[:200]}")

if __name__ == "__main__":
    main()