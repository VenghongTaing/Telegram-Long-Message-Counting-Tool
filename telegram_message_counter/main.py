#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import traceback

def main():
    """主函数 - 简化版本"""
    try:
        # 尝试导入ttkbootstrap
        import ttkbootstrap as ttk
        from gui_app import LongMessageCounterGUI
        
        # 创建根窗口
        root = ttk.Window(themename="morph")
        app = LongMessageCounterGUI(root)
        
        # 运行主循环
        root.mainloop()
        
    except ImportError as e:
        print(f"❌ 缺少依赖库: {e}")
        print("\n请安装依赖库:")
        print("pip install ttkbootstrap")
        
    except Exception as e:
        print(f"❌ GUI 启动失败: {e}")
        traceback.print_exc()
        
        # 尝试使用命令行模式
        if len(sys.argv) > 1 and not sys.argv[1].startswith('--'):
            print("\n尝试使用命令行模式...")
            from cli_handler import run_cli_mode
            run_cli_mode()
        else:
            print("\n使用方法:")
            print("GUI模式: python run.py")
            print("命令行模式: python run.py result.json")

if __name__ == "__main__":
    main()