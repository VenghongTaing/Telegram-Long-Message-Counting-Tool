#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram消息统计工具 - 启动器
双击此文件运行程序
"""

import os
import sys
import subprocess
import traceback
from pathlib import Path

def setup_environment():
    """设置运行环境"""
    # 将当前目录添加到Python路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)
    
    # 设置工作目录
    os.chdir(current_dir)
    
    return current_dir

def check_dependencies():
    """检查依赖"""
    try:
        import ttkbootstrap
        return True
    except ImportError:
        print("正在安装所需依赖...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "ttkbootstrap"])
            return True
        except Exception as e:
            print(f"安装依赖失败: {e}")
            return False

def run_gui_mode():
    """运行GUI模式"""
    try:
        import ttkbootstrap as ttk
        from gui_app import LongMessageCounterGUI
        
        # 创建窗口
        root = ttk.Window(themename="morph")
        root.title("Telegram Long Message Counting Tool")
        
        # 创建应用
        app = LongMessageCounterGUI(root)
        
        # 运行主循环
        root.mainloop()
        
    except Exception as e:
        print(f"GUI模式启动失败: {e}")
        traceback.print_exc()
        return False
    
    return True

def run_cli_mode():
    """运行命令行模式"""
    try:
        from cli_handler import run_cli_mode
        run_cli_mode()
        return True
    except Exception as e:
        print(f"命令行模式启动失败: {e}")
        return False

def show_welcome_screen():
    """Display welcome screen"""
    print("\n" + "="*60)
    print("    Telegram Ultra-Long Message Statistics Tool v1.0")
    print("="*60)
    print("\nPlease select a mode:")
    print("1. GUI Mode (Graphical Interface)")
    print("2. CLI Mode (Command Line Interface)")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nPlease select (1-3): ").strip()
            if choice == '1':
                return 'gui'
            elif choice == '2':
                return 'cli'
            elif choice == '3':
                return 'exit'
            else:
                print("Invalid selection. Please re-enter.")
        except KeyboardInterrupt:
            return 'exit'

# def create_desktop_shortcut():
#     """创建桌面快捷方式"""
#     if sys.platform == 'win32':
#         try:
#             import winshell
#             from win32com.client import Dispatch
            
#             desktop = winshell.desktop()
#             shortcut_path = os.path.join(desktop, "Telegram消息统计工具.lnk")
            
#             target = sys.executable
#             wDir = os.path.dirname(os.path.abspath(__file__))
#             icon = os.path.join(wDir, "assets", "icon.ico")
            
#             shell = Dispatch('WScript.Shell')
#             shortcut = shell.CreateShortCut(shortcut_path)
#             shortcut.Targetpath = target
#             shortcut.Arguments = f'"{os.path.join(wDir, "launcher.py")}"'
#             shortcut.WorkingDirectory = wDir
#             if os.path.exists(icon):
#                 shortcut.IconLocation = icon
#             shortcut.save()
            
#             print(f"已在桌面创建快捷方式: {shortcut_path}")
#             return True
#         except Exception as e:
#             print(f"创建快捷方式失败: {e}")
#             return False
#     return False

def main():
    """主函数"""
    # 设置环境
    setup_environment()
    
    # 检查依赖
    if not check_dependencies():
        print("\nPress Enter to exit...")
        input()
        return
    
    # 如果有命令行参数，直接运行对应模式
    if len(sys.argv) > 1:
        if sys.argv[1] == '--cli':
            run_cli_mode()
        else:
            run_gui_mode()
        return
    
    # 交互式选择模式
    # mode = show_welcome_screen()
    mode = run_gui_mode()
    
    if mode == 'gui':
        print("\nStarting GUI mode...")
        if not run_gui_mode():
            print("\nGUI mode startup failed, attempting command-line mode...")
            if not run_cli_mode():
                print("\nAll modes failed to start")
    elif mode == 'cli':
        print("\nStarting command-line mode...")
        run_cli_mode()
    elif mode == 'exit':
        print("\nProgram exiting")
    
    # # 询问是否创建桌面快捷方式
    # if mode != 'exit':
    #     create = input("\n是否在桌面创建快捷方式? (y/n): ").lower().strip()
    #     if create in ['y', 'yes', '是']:
    #         create_desktop_shortcut()
    
    # print("\nPress Enter to exit...")
    # input()

if __name__ == "__main__":
    main()