#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Windows标题栏修复工具 - 改进版
"""

import platform
import ctypes
from ctypes import wintypes
import sys
import time

class WindowsTitleBarFixer:
    """Windows标题栏修复器 - 改进版"""
    
    def __init__(self):
        self.is_windows = platform.system() == 'Windows'
    
    def apply_dark_titlebar(self, tk_window):
        """应用深色标题栏"""
        if not self.is_windows:
            return False, "非Windows系统"
        
        try:
            # 等待窗口完全创建
            tk_window.update()
            time.sleep(0.1)  # 给窗口一些时间完全创建
            
            # 获取窗口句柄（使用改进的方法）
            hwnd = self._get_window_handle_improved(tk_window)
            if not hwnd:
                # 尝试备用方法
                hwnd = self._get_window_handle_backup(tk_window)
            
            if not hwnd:
                return False, "无法获取窗口句柄（窗口可能尚未完全创建）"
            
            print(f"✅ 成功获取窗口句柄: {hwnd}")
            
            # 尝试应用深色标题栏
            success = self._try_dark_titlebar_methods(hwnd)
            
            if success:
                return True, "深色标题栏应用成功"
            else:
                # 尝试延迟设置
                return self._try_delayed_dark_titlebar(tk_window, hwnd)
                
        except Exception as e:
            return False, f"应用深色标题栏时发生异常: {str(e)}"
    
    def _get_window_handle_improved(self, tk_window):
        """改进的获取窗口句柄方法"""
        try:
            # 方法1: 使用tkinter的winfo_id()配合GetParent
            window_id = tk_window.winfo_id()
            
            # 首先确保窗口ID有效
            if window_id == 0:
                print("⚠️  窗口ID为0，窗口可能尚未完全创建")
                return None
            
            print(f"窗口ID: {window_id}")
            
            # 获取父窗口（顶级窗口）
            hwnd = ctypes.windll.user32.GetParent(window_id)
            
            # 如果GetParent返回0，说明已经是顶级窗口
            if hwnd == 0:
                hwnd = window_id
            
            # 验证句柄有效性
            if hwnd and self._is_valid_window(hwnd):
                return hwnd
            else:
                return None
                
        except Exception as e:
            print(f"获取窗口句柄失败（方法1）: {e}")
            return None
    
    def _get_window_handle_backup(self, tk_window):
        """备用方法获取窗口句柄"""
        try:
            # 方法2: 通过窗口标题查找
            window_title = tk_window.title()
            
            # 使用FindWindowW查找窗口
            hwnd = ctypes.windll.user32.FindWindowW(None, window_title)
            
            if hwnd and self._is_valid_window(hwnd):
                print(f"✅ 通过标题找到窗口句柄: {hwnd}")
                return hwnd
            
            # 方法3: 使用GetActiveWindow（如果窗口是激活的）
            hwnd = ctypes.windll.user32.GetActiveWindow()
            if hwnd and self._is_valid_window(hwnd):
                print(f"✅ 通过GetActiveWindow找到窗口句柄: {hwnd}")
                return hwnd
            
            # 方法4: 使用GetForegroundWindow
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            if hwnd and self._is_valid_window(hwnd):
                print(f"✅ 通过GetForegroundWindow找到窗口句柄: {hwnd}")
                return hwnd
            
            return None
            
        except Exception as e:
            print(f"备用方法获取窗口句柄失败: {e}")
            return None
    
    def _is_valid_window(self, hwnd):
        """验证窗口句柄是否有效"""
        try:
            # 检查窗口是否可见
            is_visible = ctypes.windll.user32.IsWindowVisible(hwnd)
            
            # 检查窗口是否启用
            is_enabled = ctypes.windll.user32.IsWindowEnabled(hwnd)
            
            # 获取窗口标题长度
            length = ctypes.windll.user32.GetWindowTextLengthW(hwnd)
            
            return is_visible or is_enabled or length > 0
            
        except Exception:
            return False
    
    def _try_dark_titlebar_methods(self, hwnd):
        """尝试多种深色标题栏设置方法"""
        methods = [
            self._set_dark_titlebar_dwm_20,  # Windows 11 / Win10 1903+
            self._set_dark_titlebar_dwm_19,  # Windows 10 1809-1903
            self._set_dark_titlebar_dwm_26,  # Windows 11 系统背景
            self._set_dark_titlebar_dwm_38,  # 标题栏颜色
        ]
        
        for i, method in enumerate(methods):
            try:
                if method(hwnd):
                    print(f"✅ 方法 {i+1} 成功")
                    return True
                else:
                    print(f"❌ 方法 {i+1} 失败")
            except Exception as e:
                print(f"⚠️  方法 {i+1} 异常: {e}")
        
        return False
    
    def _try_delayed_dark_titlebar(self, tk_window, hwnd):
        """延迟尝试设置深色标题栏"""
        try:
            # 延迟后重试
            def delayed_set():
                try:
                    print("🔄 延迟重试设置深色标题栏...")
                    success = self._try_dark_titlebar_methods(hwnd)
                    if success:
                        print("✅ 延迟重试成功")
                    else:
                        print("❌ 延迟重试失败")
                except Exception as e:
                    print(f"⚠️  延迟重试异常: {e}")
            
            # 延迟500毫秒后执行
            tk_window.after(500, delayed_set)
            
            return False, "正在延迟重试设置深色标题栏..."
            
        except Exception as e:
            return False, f"延迟设置失败: {str(e)}"
    
    def _set_dark_titlebar_dwm_20(self, hwnd):
        """使用DWM API常量20"""
        try:
            dwmapi = ctypes.WinDLL('dwmapi')
            DWMWA_USE_IMMERSIVE_DARK_MODE = 20
            
            value = wintypes.BOOL(True)
            result = dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(hwnd),
                DWMWA_USE_IMMERSIVE_DARK_MODE,
                ctypes.byref(value),
                ctypes.sizeof(value)
            )
            
            return result == 0
            
        except Exception:
            return False
    
    def _set_dark_titlebar_dwm_19(self, hwnd):
        """使用DWM API常量19"""
        try:
            dwmapi = ctypes.WinDLL('dwmapi')
            DWMWA_USE_IMMERSIVE_DARK_MODE_BEFORE_20H1 = 19
            
            value = wintypes.BOOL(True)
            result = dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(hwnd),
                DWMWA_USE_IMMERSIVE_DARK_MODE_BEFORE_20H1,
                ctypes.byref(value),
                ctypes.sizeof(value)
            )
            
            return result == 0
            
        except Exception:
            return False
    
    def _set_dark_titlebar_dwm_26(self, hwnd):
        """使用DWM API常量26（Windows 11系统背景）"""
        try:
            dwmapi = ctypes.WinDLL('dwmapi')
            DWMWA_SYSTEMBACKDROP_TYPE = 26
            
            # DWM_SYSTEMBACKDROP_TYPE = 3 (深色)
            value = wintypes.DWORD(3)
            result = dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(hwnd),
                DWMWA_SYSTEMBACKDROP_TYPE,
                ctypes.byref(value),
                ctypes.sizeof(value)
            )
            
            return result == 0
            
        except Exception:
            return False
    
    def _set_dark_titlebar_dwm_38(self, hwnd):
        """使用DWM API常量38（标题栏颜色）"""
        try:
            dwmapi = ctypes.WinDLL('dwmapi')
            DWMWA_CAPTION_COLOR = 38
            
            # 设置深灰色 (0x1E1E1E = 1973790)
            value = wintypes.DWORD(1973790)
            result = dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(hwnd),
                DWMWA_CAPTION_COLOR,
                ctypes.byref(value),
                ctypes.sizeof(value)
            )
            
            return result == 0
            
        except Exception:
            return False

# 便捷函数
def fix_windows_titlebar(tk_window):
    """修复Windows标题栏颜色"""
    fixer = WindowsTitleBarFixer()
    
    # 显示Windows版本信息
    version_info = fixer.detect_windows_version()
    print(f"系统信息: {version_info}")
    
    # 应用深色标题栏
    success, message = fixer.apply_dark_titlebar(tk_window)
    
    print(f"标题栏修复结果: {message}")
    return success, message

def detect_windows_version(self):
    """检测Windows版本"""
    if not self.is_windows:
        return "非Windows系统"
    
    try:
        # 获取Windows版本信息
        os_version = sys.getwindowsversion()
        major = os_version.major
        minor = os_version.minor
        build = os_version.build
        
        version_info = f"Windows {major}.{minor} (Build {build})"
        
        # 判断是否支持深色标题栏
        if major == 10:
            if build >= 22000:
                return f"{version_info} - Windows 11 (支持深色标题栏)"
            elif build >= 19041:
                return f"{version_info} - Windows 10 20H1+ (支持深色标题栏)"
            elif build >= 18362:
                return f"{version_info} - Windows 10 1903+ (支持深色标题栏)"
            elif build >= 17763:
                return f"{version_info} - Windows 10 1809 (可能支持深色标题栏)"
            else:
                return f"{version_info} - Windows 10 (可能不支持深色标题栏)"
        elif major < 10:
            return f"{version_info} - Windows {major} (不支持深色标题栏)"
        else:
            return f"{version_info} - 新版Windows (应该支持深色标题栏)"
            
    except Exception:
        return "Windows (版本未知)"

# 添加到类中
WindowsTitleBarFixer.detect_windows_version = detect_windows_version