"""
mitmproxy 脚本 - HTTP 请求/响应拦截和处理

端口配置：
- 代理监听端口: 8081
- Web 界面端口: 8082

启动方式：
1. 使用启动脚本: python run_1.py
2. 命令行启动: mitmweb -s 1.py --listen-port 8081 --web-port 8082
3. 命令行模式: mitmdump -s 1.py --listen-port 8081

访问 Web 界面: http://127.0.0.1:8082
配置代理地址: 127.0.0.1:8081
"""
from mitmproxy import http

def request(flow: http.HTTPFlow):
    """处理HTTP请求"""
    # 拦截请求地址
    if "httpbin.org/get" in flow.request.url:
        print('=' * 50)
        print('拦截到请求')
        print('请求方法:', flow.request.method)
        print('请求类型:', flow.request.scheme)
        print('请求url:', flow.request.url)
        # 获取url 键值对请求参数
        print('原始请求参数:', flow.request.query)
        # 取得所有请求参数
        print('所有请求参数键:', list(flow.request.query.keys()))
        # 修改请求参数
        flow.request.query.set_all('yoyo', ['python'])
        # 打印修改过后的参数
        print('修改后的参数 yoyo:', flow.request.query.get('yoyo'))
        print('=' * 50)


def response(flow: http.HTTPFlow):
    """处理HTTP响应"""
    # 拦截响应地址
    if "httpbin.org/get" in flow.request.url:
        print('=' * 50)
        print('拦截到响应')
        print('响应状态码:', flow.response.status_code)
        print('响应URL:', flow.request.url)
        
        try:
            # 尝试解析JSON响应
            response_data = flow.response.json()
            print('响应内容 (JSON):', response_data)
        except:
            # 如果不是JSON，打印文本内容（前500字符）
            response_text = flow.response.text[:500]
            print('响应内容 (文本):', response_text)
        
        print('=' * 50)