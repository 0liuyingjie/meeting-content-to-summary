"""
会议内容提取和总结处理器
从Excel读取会议数据并格式化为自然语言描述
"""

import pandas as pd
from datetime import datetime
from typing import List, Dict, Optional
import re


class MeetingSummary:
    """处理Excel会议数据并生成自然语言总结"""
    
    # 支持的列名映射（中文 -> 英文）
    COLUMN_MAPPINGS = {
        'topic': ['主题', 'Subject', 'Topic', '会议主题', '标题', 'Title'],
        'start_time': ['开始时间', 'Start Time', '开始日期', 'Start Date', '开始', 'Start'],
        'end_time': ['结束时间', 'End Time', '结束日期', 'End Date', '结束', 'End'],
        'required_attendees': ['必需与会者', 'Required Attendees', '必需参与者', 'Required', '必需', '必须参加'],
        'optional_attendees': ['可选与会者', 'Optional Attendees', '可选参与者', 'Optional', '可选', '可参加']
    }
    
    def __init__(self):
        """初始化会议处理器"""
        pass
    
    def _find_column(self, df: pd.DataFrame, column_names: List[str]) -> Optional[str]:
        """查找匹配的列名"""
        for col in df.columns:
            if col in column_names:
                return col
        # 不区分大小写匹配
        for col in df.columns:
            for name in column_names:
                if col.lower() == name.lower():
                    return col
        return None
    
    def _normalize_datetime(self, dt_value) -> str:
        """标准化日期时间格式"""
        if pd.isna(dt_value):
            return ""
        
        try:
            # 如果是pandas Timestamp
            if isinstance(dt_value, pd.Timestamp):
                return dt_value.strftime('%Y年%m月%d日 %H:%M')
            
            # 如果是datetime对象
            if isinstance(dt_value, datetime):
                return dt_value.strftime('%Y年%m月%d日 %H:%M')
            
            # 尝试解析字符串
            if isinstance(dt_value, str):
                # 尝试多种日期格式
                formats = [
                    '%Y-%m-%d %H:%M:%S',
                    '%Y-%m-%d %H:%M',
                    '%Y/%m/%d %H:%M:%S',
                    '%Y/%m/%d %H:%M',
                    '%Y年%m月%d日 %H:%M',
                    '%Y-%m-%d',
                    '%Y/%m/%d'
                ]
                
                for fmt in formats:
                    try:
                        parsed = datetime.strptime(dt_value, fmt)
                        return parsed.strftime('%Y年%m月%d日 %H:%M')
                    except ValueError:
                        continue
                
                # 如果无法解析，返回原字符串
                return dt_value
            
            return str(dt_value)
        except Exception:
            return str(dt_value)
    
    def _normalize_names(self, names_value) -> str:
        """标准化与会者名单格式"""
        if pd.isna(names_value):
            return "无"
        
        if isinstance(names_value, str):
            # 清理并分割
            names = re.split(r'[，,、;；\s]+', names_value.strip())
            names = [name.strip() for name in names if name.strip()]
            if not names:
                return "无"
            return '、'.join(names)
        
        return str(names_value)
    
    def read_excel(self, filePath: str) -> pd.DataFrame:
        """
        读取Excel文件
        
        Args:
            filePath: Excel文件路径
            
        Returns:
            会议DataFrame
        """
        try:
            # 读取Excel文件
            df = pd.read_excel(filePath)
            
            # 确保列名标准化
            column_mapping = {}
            for eng_name, chn_names in self.COLUMN_MAPPINGS.items():
                matched_col = self._find_column(df, chn_names)
                if matched_col:
                    column_mapping[matched_col] = eng_name
            
            # 重命名列为标准名称
            df = df.rename(columns=column_mapping)
            
            return df
            
        except Exception as e:
            raise Exception(f"读取Excel文件失败: {str(e)}")
    
    def generate_summary(self, row: pd.Series, language: str = 'zh') -> Dict:
        """
        生成单个会议的自然语言总结
        
        Args:
            row: 会议数据行
            language: 语言 (zh/en)
            
        Returns:
            包含会议信息的字典
        """
        topic = self._normalize_names(row.get('topic', '未命名会议'))
        start_time = self._normalize_datetime(row.get('start_time', ''))
        end_time = self._normalize_datetime(row.get('end_time', ''))
        required = self._normalize_names(row.get('required_attendees', '无'))
        optional = self._normalize_names(row.get('optional_attendees', '无'))
        
        if language == 'zh':
            natural_language = f"会议主题：{topic}，开始时间：{start_time}，结束时间：{end_time}，必需与会者：{required}，可选与会者：{optional}。"
        else:
            natural_language = f"Meeting: {topic}, Start: {start_time}, End: {end_time}, Required: {required}, Optional: {optional}."
        
        return {
            'topic': topic,
            'startTime': start_time,
            'endTime': end_time,
            'requiredAttendees': required,
            'optionalAttendees': optional,
            'naturalLanguage': natural_language
        }
    
    def generate_summaries(self, df: pd.DataFrame, language: str = 'zh') -> List[Dict]:
        """
        生成所有会议的自然语言总结
        
        Args:
            df: 会议DataFrame
            language: 语言
            
        Returns:
            会议总结列表
        """
        summaries = []
        
        for idx, row in df.iterrows():
            summary = self.generate_summary(row, language)
            summary['index'] = idx + 1
            summaries.append(summary)
        
        return summaries
    
    def process_file(self, filePath: str, language: str = 'zh') -> Dict:
        """
        完整的文件处理流程
        
        Args:
            filePath: Excel文件路径
            language: 输出语言
            
        Returns:
            处理结果字典
        """
        try:
            # 读取Excel
            df = self.read_excel(filePath)
            
            if df.empty:
                return {
                    'success': False,
                    'meetingCount': 0,
                    'summaries': [],
                    'error': 'Excel文件为空或无有效数据'
                }
            
            # 生成总结
            summaries = self.generate_summaries(df, language)
            
            return {
                'success': True,
                'meetingCount': len(summaries),
                'summaries': summaries,
                'error': None
            }
            
        except Exception as e:
            return {
                'success': False,
                'meetingCount': 0,
                'summaries': [],
                'error': str(e)
            }


def main():
    """主函数 - 用于测试"""
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python meeting_summary.py <excel文件路径>")
        sys.exit(1)
    
    filePath = sys.argv[1]
    processor = MeetingSummary()
    
    result = processor.process_file(filePath)
    
    if result['success']:
        print(f"成功处理 {result['meetingCount']} 个会议：\n")
        
        for summary in result['summaries']:
            print(f"会议 {summary['index']}:")
            print(f"  {summary['naturalLanguage']}")
            print()
    else:
        print(f"处理失败: {result['error']}")


if __name__ == '__main__':
    main()
