# 会议内容总结技能 (Meeting Content to Summary Skill)

## 简介

从Excel文件读取多个会议内容，并将每个会议总结成自然语言格式。

## 功能

- ✅ 读取Excel文件中的会议数据
- ✅ 智能识别多种列名格式（中英文）
- ✅ 自动解析多种日期时间格式
- ✅ 格式化为自然语言描述
- ✅ 支持处理多个会议
- ✅ 符合Microsoft Copilot Studio要求

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 创建示例Excel文件

```bash
python references/sample_data.py
```

这将创建一个 `sample_meetings.xlsx` 文件。

### 3. 测试处理

```bash
python main.py sample_meetings.xlsx
```

输出示例：
```
成功处理 3 个会议：

会议主题：Q1项目进度讨论，开始时间：2024年01月15日 09:00，结束时间：2024年01月15日 10:30，必需与会者：张三、李四，可选与会者：王五、赵六。
会议主题：技术方案评审，开始时间：2024年01月16日 14:00，结束时间：2024年01月16日 15:30，必需与会者：李四、王五，可选与会者：周七。
会议主题：客户需求确认，开始时间：2024年01月17日 09:30，结束时间：2024年01月17日 11:00，必需与会者：张三、赵六，可选与会者：无。
```

## Excel文件格式

### 必需列
- 主题 (Topic/Subject)
- 开始时间 (Start Time)
- 结束时间 (End Time)

### 可选列
- 必需与会者 (Required Attendees)
- 可选与会者 (Optional Attendees)

### 支持的列名
| 字段 | 支持的列名 |
|------|-----------|
| 主题 | 主题, Subject, Topic, 会议主题, 标题, Title |
| 开始时间 | 开始时间, Start Time, 开始日期, Start Date, 开始, Start |
| 结束时间 | 结束时间, End Time, 结束日期, End Date, 结束, End |
| 必需与会者 | 必需与会者, Required Attendees, 必需参与者, Required, 必需, 必须参加 |
| 可选与会者 | 可选与会者, Optional Attendees, 可选参与者, Optional, 可选, 可参加 |

## Microsoft Copilot Studio集成

### 使用MCP服务器

1. 启动MCP服务器：
```bash
python scripts/mcp_server.py --mode http --port 3000
```

2. 在Copilot Studio中添加MCP端点：
   - 端点URL: `http://localhost:3000/mcp`
   - 方法: POST

3. 可用工具：`read_meeting_excel`

### 使用配置文件

使用 `copilot-studio-config.json` 文件导入技能配置。

## API参考

### MeetingSummary类

```python
from scripts.meeting_summary import MeetingSummary

processor = MeetingSummary()

# 读取Excel
df = processor.read_excel('meetings.xlsx')

# 生成总结
summaries = processor.generate_summaries(df)

# 完整处理
result = processor.process_file('meetings.xlsx')
```

### 返回格式

```json
{
  "success": true,
  "meetingCount": 3,
  "summaries": [
    {
      "topic": "Q1项目进度讨论",
      "startTime": "2024年01月15日 09:00",
      "endTime": "2024年01月15日 10:30",
      "requiredAttendees": "张三、李四",
      "optionalAttendees": "王五、赵六",
      "naturalLanguage": "会议主题：Q1项目进度讨论，开始时间：..."
    }
  ],
  "error": null
}
```

## 文件结构

```
meeting-content-to-summary/
├── SKILL.md                      # 技能文档
├── README.md                     # 本文件
├── copilot-studio-config.json    # Copilot Studio配置
├── requirements.txt              # Python依赖
├── main.py                       # 主入口
├── scripts/
│   ├── meeting_summary.py        # 核心处理逻辑
│   └── mcp_server.py             # MCP服务器
└── references/
    └── sample_data.py            # 示例数据
```

## 依赖

- pandas >= 1.3.0
- openpyxl >= 3.0.0
- flask >= 2.0.0 (仅HTTP模式)

## 许可

MIT License
