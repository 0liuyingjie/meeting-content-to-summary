"""
会议内容到自然语言总结工具

将Excel中的多个会议数据格式化为自然语言描述。

使用方式：
    python main.py <excel文件路径>
    
示例输出：
    会议主题：项目进度讨论会，开始时间：2024年1月15日 09:00，结束时间：2024年1月15日 10:30，必需与会者：张三、李四，可选与会者：王五、赵六。
"""

import sys
import json
from scripts.meeting_summary import MeetingSummary


def main():
    if len(sys.argv) < 2:
        print("用法: python main.py <excel文件路径>")
        print("示例: python main.py meetings.xlsx")
        sys.exit(1)
    
    filePath = sys.argv[1]
    processor = MeetingSummary()
    
    result = processor.process_file(filePath)
    
    if result['success']:
        print(f"成功处理 {result['meetingCount']} 个会议：\n")
        
        for summary in result['summaries']:
            print(summary['naturalLanguage'])
    else:
        print(f"错误: {result['error']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
