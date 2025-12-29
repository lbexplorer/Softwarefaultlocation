# 软件故障定位数据管理系统 - 部署指南

## 系统架构

本系统采用前后端分离架构，主要包含三个核心组件：

1. **前端应用** - 基于HTML、JavaScript和Bootstrap构建的单页应用
2. **后端服务** - 基于Flask框架的RESTful API服务
3. **MongoDB数据库** - 用于存储日志、故障和测试用例数据

## 部署环境要求

- Docker 20.10+ (需要支持Docker Compose)
- 至少4GB RAM
- 10GB可用磁盘空间

## 快速部署指南

### 1. 克隆或下载项目

将项目文件下载到目标服务器上。

### 2. 启动应用

#### 使用启动脚本 (推荐)

**Linux/macOS:**
```bash
chmod +x deploy.sh
./deploy.sh
```

**Windows:**
```powershell
.deploy.ps1
```

根据脚本提示选择操作。

#### 直接使用Docker Compose

启动所有服务：
```bash
docker-compose up -d
```

停止所有服务：
```bash
docker-compose down
```

查看服务状态：
```bash
docker-compose ps
```

### 3. 访问应用

- **前端应用**: http://localhost:8080
- **后端API**: http://localhost:5000/api
- **API健康检查**: http://localhost:5000/api/health

## 详细部署配置

### 环境变量配置

系统支持通过环境变量进行配置，可以在`docker-compose.yml`文件中修改：

| 服务 | 环境变量 | 默认值 | 说明 |
|------|----------|--------|------|
| 后端 | MONGODB_HOST | mongodb | MongoDB主机地址 |
| 后端 | MONGODB_PORT | 27017 | MongoDB端口 |
| 后端 | MONGODB_DATABASE | software_fault_location | 数据库名称 |
| 后端 | FLASK_APP | app.py | Flask应用入口 |
| 后端 | FLASK_RUN_HOST | 0.0.0.0 | Flask监听地址 |
| 后端 | FLASK_RUN_PORT | 5000 | Flask监听端口 |

### 端口映射

默认端口映射：

| 服务 | 容器端口 | 主机端口 |
|------|----------|----------|
| 前端 | 8080 | 8080 |
| 后端 | 5000 | 5000 |
| MongoDB | 27017 | 27017 |

如需修改主机端口，可以在`docker-compose.yml`文件中修改对应服务的`ports`配置。

### 数据持久化

MongoDB数据会持久化存储在Docker卷`mongodb_data`中，确保容器重启后数据不会丢失。

原始数据文件存储在`data/`目录下，可以通过容器内路径`/data/import`访问。

## 数据导入

系统启动后，可以使用以下命令导入数据：

```bash
# 进入后端容器
docker exec -it backend bash

# 运行数据导入脚本
python /app/../src/import_to_mongodb.py
```

## 开发与维护

### 代码修改与重新构建

如果修改了前端或后端代码，需要重新构建镜像：

```bash
docker-compose build
docker-compose up -d
```

### 日志查看

查看服务日志：

```bash
# 查看所有服务日志
docker-compose logs

# 查看特定服务日志 (如后端)
docker-compose logs backend

# 实时查看日志
docker-compose logs -f
```

### 进入容器

```bash
# 进入前端容器
docker exec -it frontend sh

# 进入后端容器
docker exec -it backend sh

# 进入MongoDB容器
docker exec -it mongodb mongo
```

## 安全注意事项

1. **生产环境建议**：
   - 修改MongoDB默认端口
   - 为MongoDB设置用户名和密码
   - 使用HTTPS协议
   - 配置防火墙规则限制访问

2. **API安全**：
   - 生产环境中建议添加API认证机制
   - 限制CORS允许的域名

## 故障排查

### 常见问题

1. **服务无法启动**
   - 检查端口是否被占用
   - 查看日志获取详细错误信息

2. **前端无法连接后端**
   - 确保后端服务正常运行
   - 检查API_BASE_URL配置
   - 查看浏览器控制台网络请求

3. **数据库连接失败**
   - 确保MongoDB服务正常运行
   - 检查环境变量配置
   - 验证网络连通性

## 技术支持

如有问题，请联系系统管理员或开发团队。