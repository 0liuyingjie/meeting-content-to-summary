"""
示例Excel会议数据
用于测试会议内容总结功能

创建方法：
1. 打开Excel
2. 创建以下列名
3. 填入数据
4. 保存为 meetings.xlsx
"""

# Excel列名（任选其一即可）
COLUMN_NAMES = {
    '主题': ['主题', 'Subject', 'Topic', '会议主题', '标题', 'Title'],
    '开始时间': ['开始时间', 'Start Time', '开始日期', 'Start Date', '开始', 'Start'],
    '结束时间': ['结束时间', 'End Time', '结束日期', 'End Date', '结束', 'End'],
    '必需与会者': ['必需与会者', 'Required Attendees', '必需参与者', 'Required', '必需', '必须参加'],
    '可选与会者': ['可选与会者', 'Optional Attendees', '可选参与者', 'Optional', '可选', '可参加']
}

# 示例数据
SAMPLE_DATA = [
    {
        '主题': 'Q1项目进度讨论',
        '开始时间': '2024-01-15 09:00',
        '结束时间': '2024-01-15 10:30',
        '必需与会者': '张三、李四',
        '可选与会者': '王五、赵六'
    },
    {
        '主题': '技术方案评审',
        '开始时间': '2024-01-16 14:00',
        '结束时间': '2024-01-16 15:30',
        '必需与会ee': '李四、王五',
        '可选与会者': '周七'
    },
    {
        '主题': '客户需求确认',
        '开始时间': '2024-01-17 09:30',
        '结束时间': '2024-01-17 11:00',
        '必需与会者': '张三、赵六',
        '可选与会者': ''
    }
]

if __name__ == '__main__':
    # 创建示例Excel
    import pandas as pd
    
    df = pd.DataFrame(SAMPLE_DATA)
    df.to_excel('sample_meetings.xlsx', index=False)
    print("已创建示例文件: sample_meetings.xlsx")
