"""
启动脚本：使用 8081 端口作为代理监听端口，8082 端口作为 Web 界面端口
"""
import subprocess
import sys

def main():
    """启动 mitmweb 服务"""
    # 使用 8081 作为代理监听端口，8082 作为 Web 界面端口
    cmd = [
        "mitmweb",
        "-s", "1.py",
        "--listen-port", "8081",
        "--web-port", "8082"
    ]
    
    print("=" * 60)
    print("启动 mitmweb 服务")
    print(f"代理监听端口: 8081")
    print(f"Web 界面端口: 8082")
    print(f"脚本文件: 1.py")
    print("=" * 60)
    print("\n访问 Web 界面: http://127.0.0.1:8082")
    print("配置代理: 127.0.0.1:8081")
    print("\n按 Ctrl+C 停止服务\n")
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n\n服务已停止")
    except FileNotFoundError:
        print("错误: 找不到 mitmweb 命令")
        print("请确保已安装 mitmproxy: pip install mitmproxy")
        sys.exit(1)

if __name__ == "__main__":
    main()
