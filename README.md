# 软件故障定位数据管理系统

## 项目概述

软件故障定位数据管理系统是一个基于MongoDB的数据可视化与管理平台，旨在帮助用户高效地分析和管理软件故障相关数据。系统提供了完整的数据统计、可视化展示和CRUD操作功能，支持日志条目、故障摘要和测试用例的管理与分析。

## 技术栈

### 前端
- **HTML5/CSS3**：页面结构与样式
- **JavaScript (ES6+)**：前端逻辑与交互
- **Bootstrap 5**：响应式布局与UI组件
- **Chart.js**：数据可视化图表
- **http-server**：静态文件服务器

### 后端
- **Python 3.12**：后端开发语言
- **Flask**：Web应用框架
- **Flask-CORS**：跨域资源共享支持
- **pymongo**：MongoDB数据库驱动

### 数据库
- **MongoDB**：NoSQL数据库，用于存储日志、故障和测试用例数据

## 项目结构

```
dataProcess/
├── backend/                # 后端应用
│   ├── routes/            # API路由
│   │   ├── __init__.py    # 路由初始化
│   │   ├── log_entries_routes.py    # 日志条目路由
│   │   ├── fault_summaries_routes.py # 故障摘要路由
│   │   ├── test_cases_routes.py      # 测试用例路由
│   │   └── stats_routes.py           # 统计数据路由
│   ├── app.py             # Flask应用入口
│   ├── models.py          # 数据模型与JSON编码器
│   └── requirements.txt   # Python依赖
├── frontend/              # 前端应用
│   ├── js/                # JavaScript文件
│   │   ├── api.js         # API请求封装
│   │   ├── app.js         # 应用主逻辑
│   │   ├── charts.js      # 图表渲染
│   │   ├── modals.js      # 模态框处理
│   │   └── tables.js      # 表格渲染
│   ├── index.html         # 主页面
│   └── package.json       # Node.js依赖
├── data/                  # 数据文件
├── src/                   # 数据处理脚本
│   ├── formatData.py      # 数据格式化
│   ├── import_to_mongodb.py # 数据导入MongoDB
│   └── view_mongodb_data.py # 数据查看工具
└── 启动流程文档.md        # 系统启动说明
```

## 功能特性

### 1. 数据概览
- 实时显示日志总数、故障总数和测试用例总数
- 提供数据统计概览，直观了解数据规模

### 2. 数据可视化
- **日志级别统计**：饼图展示不同日志级别的分布情况
- **日志子系统统计**：柱状图展示不同子系统的日志数量
- **故障类型统计**：饼图展示不同故障类型的分布
- **故障子系统统计**：柱状图展示不同子系统的故障数量

### 3. 数据管理
- **日志条目管理**：支持查看、添加、编辑和删除日志条目
- **故障摘要管理**：支持查看、添加、编辑和删除故障摘要
- **测试用例管理**：支持查看、添加、编辑和删除测试用例

### 4. 数据筛选与搜索
- 支持按子系统、日志级别筛选日志条目
- 支持按关键字搜索日志内容
- 支持分页浏览大量数据

## 快速开始

### 环境要求
- Python 3.12+
- Node.js 18+
- MongoDB 4.4+

### 安装步骤

#### 1. 安装后端依赖
```bash
cd backend
pip install -r requirements.txt
```

#### 2. 安装前端依赖
```bash
cd frontend
npm install
```

#### 3. 数据准备
1. 确保MongoDB服务已启动
2. 使用`src/import_to_mongodb.py`脚本导入数据：
   ```bash
   cd src
   python import_to_mongodb.py
   ```

### 运行步骤

#### 1. 启动MongoDB服务
```bash
# Windows环境
"D:\Software\MongoDB\bin\mongod.exe" --dbpath "D:\Software\MongoDB\data"

# Linux/Mac环境
mongod --dbpath /path/to/mongodb/data
```

#### 2. 启动后端服务
```bash
cd backend
python app.py
```
后端服务将在`http://localhost:5000`启动

#### 3. 启动前端服务
```bash
cd frontend
npm start
```
前端服务将在`http://localhost:8080`启动

#### 4. 访问系统
在浏览器中打开`http://localhost:8080`即可访问系统

### 验证服务

#### 验证MongoDB服务
```bash
# 检查MongoDB进程
ps -ef | grep mongod  # Linux/Mac
Get-Process -Name mongod  # Windows PowerShell
```

#### 验证后端服务
```bash
curl http://localhost:5000/api/health
```
如果返回 `{"status":"healthy","message":"API is running"}`，表示后端服务启动成功

#### 验证前端服务
打开浏览器访问 `http://localhost:8080`，检查页面是否正常加载

## 常见问题及解决方法

### 1. MongoDB启动失败
- 检查数据目录是否存在：`C:\data\db` 或指定的自定义目录
- 检查是否有其他MongoDB进程正在运行：`Get-Process -Name mongod` (Windows)
- 检查端口27017是否被占用：`netstat -ano | findstr :27017` (Windows)

### 2. 后端服务启动失败
- 检查依赖是否安装完整：`pip install -r requirements.txt`
- 检查MongoDB是否正在运行
- 检查端口5000是否被占用：`netstat -ano | findstr :5000` (Windows)
- 查看控制台错误信息，根据错误提示进行修复

### 3. 前端无法加载数据
- 检查后端服务是否正在运行
- 检查浏览器控制台是否有跨域错误
- 检查API请求URL是否正确
- 确保数据已成功导入MongoDB

### 4. 前端页面样式异常
- 检查前端依赖是否安装完整：`npm install`
- 检查网络连接，确保Bootstrap和Chart.js等CDN资源能正常加载

## 测试脚本

### 数据库连接测试
```python
# test_db_connection.py
from pymongo import MongoClient

try:
    client = MongoClient('localhost', 27017)
    client.admin.command('ping')
    print("✓ MongoDB连接成功")
    
    db = client['software_fault_location']
    collections = db.list_collection_names()
    print(f"数据库集合: {collections}")
    
except Exception as e:
    print(f"✗ MongoDB连接失败: {e}")
```

### 后端API测试
```bash
# 测试健康检查接口
curl http://localhost:5000/api/health

# 测试数据接口(示例)
curl http://localhost:5000/api/test_cases
```

## API接口说明

### 健康检查
```
GET /api/health
```
检查API服务是否正常运行

### 数据统计
```
GET /api/stats/overview
GET /api/stats/logs/by_level
GET /api/stats/logs/by_subsystem
GET /api/stats/faults/by_type
GET /api/stats/faults/by_subsystem
```
获取各类数据的统计信息

### 日志条目
```
GET /api/log_entries
GET /api/log_entries/<id>
POST /api/log_entries
PUT /api/log_entries/<id>
DELETE /api/log_entries/<id>
```
日志条目的CRUD操作

### 故障摘要
```
GET /api/fault_summaries
GET /api/fault_summaries/<id>
POST /api/fault_summaries
PUT /api/fault_summaries/<id>
DELETE /api/fault_summaries/<id>
```
故障摘要的CRUD操作

### 测试用例
```
GET /api/test_cases
GET /api/test_cases/<id>
POST /api/test_cases
PUT /api/test_cases/<id>
DELETE /api/test_cases/<id>
```
测试用例的CRUD操作

## 数据模型

### 日志条目 (log_entries)
- `_id`: 唯一标识符
- `timestamp`: 时间戳
- `log_level`: 日志级别 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `subsystem`: 所属子系统
- `message`: 日志内容
- `source_file`: 源文件
- `line_number`: 行号

### 故障摘要 (fault_summaries)
- `_id`: 唯一标识符
- `fault_id`: 故障ID
- `subsystem`: 所属子系统
- `fault_type`: 故障类型
- `description`: 故障描述
- `severity`: 严重程度
- `status`: 故障状态
- `created_at`: 创建时间

### 测试用例 (test_cases)
- `_id`: 唯一标识符
- `test_id`: 测试用例ID
- `subsystem`: 所属子系统
- `test_name`: 测试名称
- `test_description`: 测试描述
- `expected_result`: 预期结果
- `actual_result`: 实际结果
- `status`: 测试状态

## 注意事项

1. **数据导入**：首次运行前需使用`src/import_to_mongodb.py`脚本导入数据
2. **端口冲突**：确保5000端口（后端）和8080端口（前端）未被占用
3. **跨域问题**：后端已配置CORS，允许前端跨域访问
4. **数据备份**：定期备份MongoDB数据库，避免数据丢失
5. **性能优化**：对于大规模数据，建议启用MongoDB索引以提高查询性能

## 开发说明

### 前端开发
- 前端代码位于`frontend/`目录
- 使用Bootstrap进行UI组件开发
- 使用Chart.js实现数据可视化
- 使用fetch API与后端通信

### 后端开发
- 后端代码位于`backend/`目录
- 使用Flask蓝图组织路由
- 使用pymongo与MongoDB交互
- 实现RESTful API设计规范

## 许可证

本项目采用MIT许可证，详见LICENSE文件。
