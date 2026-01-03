#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import json
from datetime import datetime, timedelta
from message_counter import MessageCounter
import config

def run_cli_mode():
    """运行命令行模式"""
    print("🚀 Telegram 超长信息统计工具 - 命令行模式")
    print("=" * 60)
    
    if len(sys.argv) < 3:  # main.py --cli result.json
        print("用法: python main.py --cli result.json [开始日期] [结束日期] [最小长度]")
        print("示例: python main.py --cli result.json")
        print("      将自动使用昨天的日期到今天")
        print("      时间固定: 开始=10:00:00, 结束=01:00:00")
        return
    
    json_file = sys.argv[2]
    start_date = sys.argv[3] if len(sys.argv) > 3 else None
    end_date = sys.argv[4] if len(sys.argv) > 4 else None
    min_length = int(sys.argv[5]) if len(sys.argv) > 5 else config.Config.DEFAULT_MIN_LENGTH
    
    # 固定时间
    FIXED_START_TIME = config.Config.FIXED_START_TIME
    FIXED_END_TIME = config.Config.FIXED_END_TIME
    
    # 如果没有指定日期, 使用昨天到今天
    if not start_date:
        start_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    # 组合日期和时间
    start_time = f"{start_date} {FIXED_START_TIME}"
    end_time = f"{end_date} {FIXED_END_TIME}"
    
    try:
        # 创建统计器
        counter = MessageCounter(config.Config)
        
        # 解析时间范围
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S")
        
        # 检查跨天逻辑
        if end_datetime <= start_datetime:
            if FIXED_END_TIME == "01:00:00" and end_datetime <= start_datetime:
                end_datetime = end_datetime + timedelta(days=1)
                end_time = end_datetime.strftime("%Y-%m-%d %H:%M:%S")
                print(f"⚠️  已自动调整结束时间到第二天: {end_time}")
        
        # 执行统计
        stats = counter.count_messages(json_file, start_datetime, end_datetime, min_length)
        
        # 显示结果
        result_text = counter.format_results(stats, start_time, end_time, min_length)
        print(result_text)
        
        # 额外信息
        if stats['total_messages'] > 0:
            percentage = (stats['long_messages'] / stats['total_messages']) * 100
            print(f"📊 额外统计信息:")
            print(f"   超长信息比例: {percentage:.2f}%")
            print(f"   短信息数: {stats['short_messages']:,}")
            print(f"   最长消息长度: {stats['longest_length']:,} 字符")
            if stats['data_start_time']:
                print(f"   最晚消息: {stats['data_end_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        
        print("=" * 60)
        print(f"✅ 统计完成！")
        
    except FileNotFoundError as e:
        print(f"❌ 错误: {e}")
    except json.JSONDecodeError as e:
        print(f"❌ JSON解析错误: {e}")
    except ValueError as e:
        print(f"❌ 参数错误: {e}")
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        import traceback
        traceback.print_exc()