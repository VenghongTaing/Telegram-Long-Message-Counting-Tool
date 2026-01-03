#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
from datetime import datetime
from pathlib import Path

class MessageCounter:
    """消息统计器"""
    
    def __init__(self, config):
        self.config = config
    
    def count_messages(self, json_file, start_datetime, end_datetime, min_length):
        """
        统计消息
        
        Args:
            json_file: JSON文件路径
            start_datetime: 开始时间
            end_datetime: 结束时间
            min_length: 最小长度
        
        Returns:
            dict: 统计结果
        """
        # 验证文件
        if not Path(json_file).exists():
            raise FileNotFoundError(f"文件不存在: {json_file}")
        
        # 加载数据
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # 初始化统计变量
        stats = {
            'total_messages': 0,
            'long_messages': 0,
            'short_messages': 0,
            'longest_length': 0,
            'data_start_time': None,
            'data_end_time': None,
            'message_times': []
        }
        
        # 统计所有消息
        for message in data.get('messages', []):
            # 跳过系统消息
            if message.get('type') == 'service':
                continue
            
            stats['total_messages'] += 1
            
            # 检查时间范围
            if start_datetime or end_datetime:
                msg_time = self._parse_message_time(message)
                if msg_time is None:
                    continue
                
                # 记录消息时间
                stats['message_times'].append(msg_time)
                
                # 检查是否在时间范围内
                if start_datetime and msg_time < start_datetime:
                    continue
                if end_datetime and msg_time > end_datetime:
                    continue
            
            # 计算文本长度
            text_length = self._calculate_text_length(message)
            
            # 更新最长消息长度
            if text_length > stats['longest_length']:
                stats['longest_length'] = text_length
            
            # 检查是否是超长信息
            if text_length >= min_length:
                stats['long_messages'] += 1
            else:
                stats['short_messages'] += 1
        
        # 计算数据时间范围
        if stats['message_times']:
            stats['data_start_time'] = min(stats['message_times'])
            stats['data_end_time'] = max(stats['message_times'])
        
        # 移除不需要返回的数据
        del stats['message_times']
        
        return stats
    
    def _parse_message_time(self, message):
        """解析消息时间"""
        try:
            time_str = message.get('date', '')
            if 'T' in time_str:
                return datetime.fromisoformat(time_str.replace('Z', '+00:00'))
            else:
                return datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%S")
        except Exception:
            return None
    
    def _calculate_text_length(self, message):
        """计算消息文本长度"""
        text_content = message.get('text', '')
        
        if isinstance(text_content, str):
            return len(text_content)
        elif isinstance(text_content, list):
            # 处理带格式的文本
            full_text = ''
            for item in text_content:
                if isinstance(item, str):
                    full_text += item
                elif isinstance(item, dict) and 'text' in item:
                    full_text += item['text']
            return len(full_text)
        
        return 0
    
    def format_results(self, stats, start_time, end_time, min_length):
        """格式化统计结果"""
        output = []
        output.append("=" * 60)
        output.append("📊 TELEGRAM 超长信息统计结果")
        output.append("=" * 60)
        
        # output.append("🔧 统计参数:")
        # output.append(f"   最小长度: {min_length} 字符")
        # output.append(f"   开始时间: {start_time}")
        # output.append(f"   结束时间: {end_time}")
        # output.append("")
        
        # 显示数据本身的时间范围
        # if stats['data_start_time'] and stats['data_end_time']:
        #     output.append("📅 数据时间范围:")
        #     output.append(f"   最早消息: {stats['data_start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        #     output.append("")
        
        output.append("📈 统计结果:")
        output.append(f"   总消息数: {stats['total_messages']:,}")
        output.append(f"   长信息数: {stats['long_messages']:,}")
        output.append("")
        
        output.append("=" * 60)
        
        return "\n".join(output)