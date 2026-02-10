"""
MCP服务器 - 为Microsoft Copilot Studio提供会议内容总结工具
"""

import json
from typing import Dict, Any
from scripts.meeting_summary import MeetingSummary


class MCPServer:
    """MCP服务器实现"""
    
    def __init__(self):
        """初始化MCP服务器"""
        self.meeting_processor = MeetingSummary()
        self.tools = self._register_tools()
    
    def _register_tools(self) -> Dict:
        """注册可用的工具"""
        return {
            'read_meeting_excel': {
                'name': 'read_meeting_excel',
                'description': '读取Excel文件中的会议数据并生成自然语言总结',
                'input_schema': {
                    'type': 'object',
                    'properties': {
                        'filePath': {
                            'type': 'string',
                            'description': 'Excel文件路径，支持.xlsx和.xls格式'
                        },
                        'dateFormat': {
                            'type': 'string',
                            'description': '日期格式（可选），默认自动识别'
                        },
                        'outputLanguage': {
                            'type': 'string',
                            'description': '输出语言：zh（中文，默认）或 en（英文）'
                        }
                    },
                    'required': ['filePath']
                },
                'output_schema': {
                    'type': 'object',
                    'properties': {
                        'success': {'type': 'boolean'},
                        'meetingCount': {'type': 'integer'},
                        'summaries': {'type': 'array'},
                        'error': {'type': 'string'}
                    }
                },
                'handler': self._handle_read_meeting_excel
            }
        }
    
    def _handle_read_meeting_excel(self, arguments: Dict[str, Any]) -> Dict:
        """
        处理读取会议Excel文件的请求
        
        Args:
            arguments: 工具参数
            
        Returns:
            处理结果
        """
        filePath = arguments.get('filePath')
        language = arguments.get('outputLanguage', 'zh')
        
        if not filePath:
            return {
                'success': False,
                'meetingCount': 0,
                'summaries': [],
                'error': '缺少必需参数: filePath'
            }
        
        return self.meeting_processor.process_file(filePath, language)
    
    def handle_request(self, tool_name: str, arguments: Dict[str, Any]) -> Dict:
        """
        处理MCP请求
        
        Args:
            tool_name: 工具名称
            arguments: 工具参数
            
        Returns:
            工具执行结果
        """
        if tool_name not in self.tools:
            return {
                'success': False,
                'error': f'未知工具: {tool_name}'
            }
        
        tool = self.tools[tool_name]
        return tool['handler'](arguments)
    
    def get_tools_list(self) -> Dict:
        """获取工具列表"""
        return {
            'tools': [
                {
                    'name': name,
                    'description': tool['description'],
                    'input_schema': tool['input_schema']
                }
                for name, tool in self.tools.items()
            ]
        }
    
    def run_stdio(self):
        """以stdio模式运行MCP服务器"""
        import sys
        
        while True:
            try:
                line = sys.stdin.readline()
                if not line:
                    break
                
                request = json.loads(line.strip())
                
                if request.get('method') == 'tools/list':
                    response = self.get_tools_list()
                elif request.get('method') == 'tools/call':
                    tool_name = request.get('params', {}).get('name')
                    arguments = request.get('params', {}).get('arguments', {})
                    response = self.handle_request(tool_name, arguments)
                else:
                    response = {'error': f'未知方法: {request.get("method")}'}
                
                print(json.dumps(response))
                sys.stdout.flush()
                
            except Exception as e:
                error_response = {
                    'success': False,
                    'error': str(e)
                }
                print(json.dumps(error_response))
                sys.stdout.flush()
    
    def run_http(self, host: str = '0.0.0.0', port: int = 3000):
        """以HTTP模式运行MCP服务器"""
        from flask import Flask, request, jsonify
        
        app = Flask(__name__)
        
        @app.route('/mcp', methods=['POST'])
        def handle_mcp():
            data = request.json
            
            if data.get('method') == 'tools/list':
                return jsonify(self.get_tools_list())
            
            elif data.get('method') == 'tools/call':
                tool_name = data.get('params', {}).get('name')
                arguments = data.get('params', {}).get('arguments', {})
                result = self.handle_request(tool_name, arguments)
                return jsonify(result)
            
            return jsonify({'error': f'未知方法: {data.get("method")}'}), 400
        
        @app.route('/health', methods=['GET'])
        def health():
            return jsonify({'status': 'ok'})
        
        print(f"MCP服务器运行在 http://{host}:{port}")
        app.run(host=host, port=port)


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='会议内容总结MCP服务器')
    parser.add_argument('--mode', choices=['stdio', 'http'], default='stdio',
                       help='运行模式')
    parser.add_argument('--host', default='0.0.0.0', help='HTTP服务器主机')
    parser.add_argument('--port', type=int, default=3000, help='HTTP服务器端口')
    
    args = parser.parse_args()
    
    server = MCPServer()
    
    if args.mode == 'stdio':
        server.run_stdio()
    else:
        server.run_http(args.host, args.port)


if __name__ == '__main__':
    main()
