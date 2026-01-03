#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from datetime import datetime, timedelta
import config

class TimeUtils:
    """时间工具类"""
    
    @staticmethod
    def set_time_preset(preset, start_date_var, end_date_var):
        """设置时间预设"""
        now = datetime.now()
        
        if preset == 'today':
            start_date = now
            end_date = now + timedelta(days=1)
        elif preset == 'yesterday':
            start_date = now - timedelta(days=1)
            end_date = now
        elif preset == 'day_before_yesterday':
            start_date = now - timedelta(days=2)
            end_date = now - timedelta(days=1)
        elif preset == 'last_3_days':
            start_date = now - timedelta(days=3)
            end_date = now + timedelta(days=1)
        elif preset == 'last_7_days':
            start_date = now - timedelta(days=7)
            end_date = now + timedelta(days=1)
        else:
            start_date = now
            end_date = now + timedelta(days=1)
        
        # 只设置日期, 时间保持固定值
        start_date_var.set(start_date.strftime("%Y-%m-%d"))
        end_date_var.set(end_date.strftime("%Y-%m-%d"))
    
    @staticmethod
    def parse_datetime(date_str, time_str):
        """解析日期时间字符串"""
        if not date_str:
            return None
        
        try:
            datetime_str = f"{date_str} {time_str}"
            return datetime.strptime(datetime_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            try:
                datetime_str = f"{date_str} {time_str}"
                return datetime.strptime(datetime_str, "%Y/%m/%d %H:%M:%S")
            except:
                return None
    
    @staticmethod
    def adjust_cross_day_time(start_datetime, end_datetime):
        """调整跨天时间逻辑"""
        if end_datetime <= start_datetime:
            # 检查是否是固定结束时间导致的跨天问题
            if config.Config.FIXED_END_TIME == "01:00:00" and end_datetime <= start_datetime:
                end_datetime = end_datetime + timedelta(days=1)
        
        return end_datetime
    
    @staticmethod
    def get_current_time_string():
        """获取当前时间字符串"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    @staticmethod
    def format_time_range(start_datetime, end_datetime):
        """格式化时间范围"""
        if not start_datetime or not end_datetime:
            return ""
        
        start_str = start_datetime.strftime("%Y-%m-%d %H:%M:%S")
        end_str = end_datetime.strftime("%Y-%m-%d %H:%M:%S")
        
        return f"{start_str} 到 {end_str}"