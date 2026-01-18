# 大众点评数据采集工具

一个基于 mitmproxy 和 pyautogui 的大众点评数据采集工具，通过拦截 HTTP 请求和模拟页面滚动来自动采集景点信息和评论数据。

## 📋 项目简介

本项目实现了对大众点评小程序的数据自动化采集，主要功能包括：

- 🎯 **景点列表采集**：自动拦截并解析景点列表 API，保存到 MySQL 数据库
- 💬 **评论数据采集**：拦截评论列表 API，保存为 CSV 文件
- 🔄 **自动滚动**：使用 pyautogui 模拟页面滚动，触发数据加载
- 🔧 **代理管理**：自动设置和恢复系统代理（支持 Windows 和 macOS）
- ⏸️ **暂停控制**：支持键盘快捷键暂停/继续采集（空格键）
- 🛡️ **自动恢复**：mitmweb 服务异常退出时自动重启

## ✨ 功能特性

- ✅ 完全自动化的数据采集流程
- ✅ 支持 Windows 和 macOS 双平台
- ✅ 自动代理配置和恢复
- ✅ 数据持久化（MySQL 数据库 + CSV 文件）
- ✅ 实时监控 mitmweb 服务状态
- ✅ 可暂停/继续的采集控制
- ✅ 详细的日志记录

## 🛠️ 技术栈

- **Python 3.12+**
- **mitmproxy** - HTTP/HTTPS 代理工具
- **pyautogui** - GUI 自动化（模拟滚动）
- **pymysql** - MySQL 数据库操作
- **python-dotenv** - 环境变量管理

## 📦 环境要求

- Python 3.12 或更高版本
- MySQL 数据库（可选，用于景点数据存储）
- Windows 或 macOS 操作系统

## 🚀 快速开始

### 1. 安装依赖

推荐使用 `uv` 进行依赖管理：

```bash
uv pip install -r requirements.txt
```

或者使用传统的 pip：

```bash
pip install -r requirements.txt
```

### 2. 配置数据库（可选）

如果需要使用数据库存储景点数据，需要创建 `.env` 文件：

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=dianping_spiders
DB_CHARSET=utf8mb4
```

**注意**：`.env` 文件包含敏感信息，已被 `.gitignore` 忽略，不会提交到版本库。

### 3. 运行程序

#### 方式一：使用主程序（推荐）

```bash
python main.py
```

主程序会自动：
- 启动 mitmweb 代理服务（监听端口 8081，Web界面端口 8082）
- 设置系统代理（127.0.0.1:8081）
- 等待 3 秒后开始自动滚动采集

#### 方式二：使用简单启动脚本

```bash
python run_1.py
```

这会启动 mitmweb 服务，需要手动配置代理。

### 4. 操作步骤

1. 运行 `python main.py`
2. 程序启动后会自动设置代理（Windows/macOS）
3. 打开 **PC 微信**，进入**大众点评小程序**
4. 打开**景点列表页**或**评论列表页**
5. 程序会在 3 秒倒计时后开始自动滚动采集

### 5. 控制操作

程序运行期间可以使用以下快捷键：

- **空格键**：暂停/继续采集
- **ESC 键**：退出程序

## 📁 项目结构

```
dianping-main/
├── main.py                  # 主程序入口
├── run_1.py                 # 简单启动脚本
├── 1.py                     # mitmproxy 示例脚本
├── config.py                # 数据库配置文件
├── requirements.txt         # Python 依赖包列表
├── README.md               # 项目说明文档
├── .env                    # 环境变量配置（需自行创建）
└── src/                    # 源代码目录
    ├── dianping_web.py     # 网页爬虫方式（请求+解析HTML）
    ├── jingdian_list.py    # 景点列表拦截脚本
    ├── pinglun_list.py     # 评论列表拦截脚本
    └── mysql.py            # MySQL 数据库封装类
└── log/                    # 日志目录
    ├── mitm_log/           # mitmweb 日志
    ├── dianping_responses/ # API 响应原始数据
    └── dianping_csv/       # 评论数据 CSV 文件
```

## 🔍 核心模块说明

### 1. main.py - 主程序

负责整体流程控制：
- `ProxyManager`: 管理系统代理的设置和恢复
- `MitmWebManager`: 管理 mitmweb 服务的启动、监控和重启
- `ScrollController`: 控制滚动状态和暂停/继续
- `scroll()`: 执行滚动操作的核心函数

### 2. src/pinglun_list.py - 评论采集

拦截评论列表 API (`m.dianping.com/ugc/review/reviewlist`)，解析并保存：
- 自动保存原始 JSON 响应到 `log/dianping_responses/{shop_uuid}/`
- 解析评论数据并追加到 CSV 文件 `log/dianping_csv/{shop_uuid}.csv`

**数据字段**：
- `reviewId`: 评论ID
- `shopUuid`: 店铺UUID
- `userId`: 用户ID
- `addTime`: 评论时间
- `text`: 评论文本
- `pics`: 评论图片URL（逗号分隔）
- `star`: 评分星级
- `offset`: 分页偏移量

### 3. src/jingdian_list.py - 景点采集

拦截景点列表 API，解析并保存到 MySQL 数据库：

**数据库表结构**：`attractions` 表包含以下字段：
- `shopUuid` (主键): 店铺唯一标识
- `categoryName`: 分类名称
- `name`: 景点名称
- `defaultPic`: 默认图片URL
- `priceText`: 价格信息
- `recommendReason`: 推荐理由
- `regionName`: 地区名称
- `reviewCount`: 评论数量
- `starScore`: 星级评分
- 以及其他位置、分类等字段

### 4. src/mysql.py - 数据库操作

提供单例模式的 MySQL 连接管理：
- 自动从 `.env` 文件读取配置
- 使用连接池管理数据库连接
- 支持事务提交和错误处理

### 5. src/dianping_web.py - 网页爬虫

备用方案：通过直接请求网页并解析 HTML 获取景点信息（不使用代理拦截）。

## ⚙️ 配置说明

### 端口配置

- **代理监听端口**：8081（mitmproxy 监听端口，在 `main.py` 的 `MitmWebManager` 中配置）
- **Web 界面端口**：8082（访问 `http://localhost:8082` 查看 mitmweb 界面）

### 代理配置

程序会自动设置系统代理，如果自动设置失败，可以手动配置：

**Windows**：
1. 打开"设置" → "网络和 Internet" → "代理"
2. 配置代理地址：`127.0.0.1:8081`

**macOS**：
1. 打开"系统偏好设置" → "网络" → "高级" → "代理"
2. 配置 HTTP/HTTPS 代理：`127.0.0.1:8081`

## 📊 数据存储

### 评论数据（CSV）

评论数据保存在 `log/dianping_csv/` 目录下，每个店铺一个 CSV 文件：
- 文件名格式：`{shop_uuid}.csv`
- 使用 UTF-8 with BOM 编码，方便 Excel 打开
- 支持追加模式，多次采集会自动合并

### 景点数据（MySQL）

景点数据保存在 MySQL 数据库的 `attractions` 表中：
- 使用 `ON DUPLICATE KEY UPDATE` 避免重复数据
- 自动更新 `updated_at` 时间戳

### 原始响应（JSON）

API 响应原始数据保存在 `log/dianping_responses/{shop_uuid}/` 目录下：
- 文件名格式：`{timestamp}_{offset}.json`
- 可用于数据回溯和调试

## 🔧 故障排查

### 1. mitmweb 启动失败

**问题**：提示找不到 `mitmweb` 命令

**解决方案**：
```bash
pip install mitmproxy
```

### 2. 代理设置失败

**问题**：程序提示代理设置失败

**解决方案**：
- Windows: 需要管理员权限运行程序
- macOS: 可能需要在"系统偏好设置"中允许权限

### 3. 无法拦截数据

**问题**：程序运行但无法拦截到数据

**解决方案**：
- 确认已打开大众点评小程序
- 确认系统代理已正确设置
- 检查 mitmweb 是否正常运行（访问 `http://localhost:8082` 查看 Web 界面）

### 4. 数据库连接失败

**问题**：提示数据库连接错误

**解决方案**：
- 检查 `.env` 文件配置是否正确
- 确认 MySQL 服务是否启动
- 确认数据库 `dianping_spiders` 是否已创建

## ⚠️ 注意事项

1. **合法使用**：本工具仅供学习研究使用，请遵守大众点评的服务条款和相关法律法规
2. **数据量控制**：建议控制采集频率，避免对服务器造成过大压力
3. **代理证书**：首次使用 mitmproxy 需要在设备上安装证书（访问 `mitm.it` 下载）
4. **权限要求**：自动设置代理可能需要管理员权限
5. **程序退出**：程序退出时会自动恢复代理设置，但建议手动检查一次

## 📝 开发说明

### 修改拦截目标

要修改拦截的 API 地址，编辑对应的脚本文件：

- 评论采集：修改 `src/pinglun_list.py` 中的 `TARGET_URL_PATTERN`
- 景点采集：修改 `src/jingdian_list.py` 中的 `TARGET_URL_PATTERN`

### 调整滚动参数

在 `main.py` 的 `main()` 函数中修改 `scroll()` 参数：

```python
scroll(
    scroll_count=99999,                    # 滚动次数
    scroll_pause=random.randint(3, 5),    # 滚动间隔（秒）
    speed=random.randint(-2000, -1000)    # 滚动速度（负值向下）
)
```

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📮 联系方式

如有问题或建议，请通过 Issue 反馈。

---

**免责声明**：本项目仅用于技术研究和学习目的，使用本工具进行数据采集时请遵守相关法律法规和网站服务条款。