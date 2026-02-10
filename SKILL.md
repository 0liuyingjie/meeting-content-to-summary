# Meeting Content to Summary Skill

从Excel文件读取多个会议内容，并将每个会议总结成自然语言格式。

## 功能

从Excel文件读取会议数据并格式化为自然语言描述。处理Excel中的多个会议，生成包含以下信息的自然语言描述：
- 会议主题
- 开始日期时间
- 结束日期时间  
- 必需与会者
- 可选与会者

## 使用方式

### MCP服务器模式

启动MCP服务器：
```bash
python scripts/mcp_server.py
```

服务器提供以下工具：
- `read_meeting_excel`: 读取Excel文件中的所有会议并生成自然语言总结

### 直接使用Python模块

```python
from scripts.meeting_summary import MeetingSummary

# 创建处理器
processor = MeetingSummary()

# 读取Excel文件
meetings = processor.read_excel('meetings.xlsx')

# 生成自然语言总结
summaries = processor.generate_summaries(meetings)

for summary in summaries:
    print(summary)
```

## 输入Excel格式

支持以下列名（不区分大小写）：
- 主题/Subject/Topic/会议主题
- 开始时间/Start Time/开始日期
- 结束时间/End Time/结束日期
- 必需与会者/Required Attendees/必需参与者/Required
- 可选与会者/Optional Attendees/可选参与者/Optional

## 输出示例

对于Excel中的每个会议，输出如下格式：
```
会议主题：项目进度讨论会，开始时间：2024年1月15日 09:00，结束时间：2024年1月15日 10:30，必需与会者：张三、李四，可选与会者：王五、赵六。
```

## Excel示例文件

创建包含以下列的Excel文件：

| 主题 | 开始时间 | 结束时间 | 必需与会者 | 可选与会者 |
|------|---------|---------|-----------|-----------|
| 项目进度讨论 | 2024/1/15 9:00 | 2024/1/15 10:30 | 张三,李四 | 王五,赵六 |
| 技术评审会议 | 2024/1/16 14:00 | 2024/1/16 15:30 | 李四,王五 | |

## Microsoft Copilot Studio集成

使用 `copilot-studio-config.json` 文件配置技能。

## 依赖

- pandas>=1.3.0
- openpyxl>=3.0.0
