# MongoDB Compass 使用指南

## 一、为什么在MongoDB Compass中看不到数据库

您可能遇到以下几种情况：

1. **MongoDB Compass未安装**：需要先下载并安装MongoDB Compass
2. **连接参数不正确**：主机、端口或数据库名称设置错误
3. **需要创建连接配置**：首次使用需要配置MongoDB连接
4. **数据库权限问题**：可能需要认证信息（当前我们的MongoDB实例未启用认证）

## 二、MongoDB Compass下载与安装

### 1. 下载MongoDB Compass

访问MongoDB官方下载页面：
https://www.mongodb.com/try/download/compass

选择适合Windows系统的版本（推荐使用.msi安装包）

### 2. 安装MongoDB Compass

- 双击下载的.msi文件开始安装
- 按照安装向导的提示完成安装
- 安装完成后，启动MongoDB Compass

## 三、连接到MongoDB服务器

### 1. 启动MongoDB Compass

安装完成后，从开始菜单或桌面快捷方式启动MongoDB Compass。

### 2. 配置连接参数

在MongoDB Compass的连接界面中，输入以下参数：

- **Hostname**：`localhost` 或 `127.0.0.1`
- **Port**：`27017`（MongoDB默认端口）
- **Database**：`software_fault_location`（数据导入的数据库名称）

### 3. 建立连接

- 点击"Connect"按钮建立连接
- 如果连接成功，您将看到数据库列表

## 四、查看导入的数据

### 1. 选择数据库

在左侧导航栏中，找到并点击 `software_fault_location` 数据库

### 2. 查看集合

在数据库下，您将看到所有的集合（类似于关系数据库中的表）

### 3. 查看文档

- 点击某个集合名称，查看其中的文档
- 您可以使用筛选、排序和分页功能查看数据

## 五、使用Python脚本管理数据

如果您暂时无法安装MongoDB Compass，可以继续使用我们创建的Python脚本来查看数据：

```bash
C:\Users\Administrator\python-sdk\python3.13.2\python.exe .\src\view_mongodb_data.py --db-name software_fault_location
```

## 六、常见问题排查

### 1. 连接失败

- 检查MongoDB服务器是否正在运行
- 确认连接参数是否正确（主机、端口）
- 检查防火墙设置是否允许连接MongoDB端口

### 2. 看不到数据库

- 确认数据库名称是否正确（应为`software_fault_location`）
- 检查用户是否有访问该数据库的权限
- 确认数据是否已经成功导入

### 3. 数据显示问题

- 尝试刷新集合列表
- 使用筛选功能查找特定数据
- 检查数据导入过程是否有错误日志

## 七、MongoDB基本命令（可选）

如果您安装了MongoDB Shell（mongosh），可以使用以下命令查看数据：

```bash
# 连接到MongoDB
export PATH="$PATH:/path/to/mongodb/bin"
mongosh

# 列出所有数据库
show dbs

# 选择数据库
use software_fault_location

# 列出所有集合
show collections

# 查看集合中的文档（前10个）
 db.your_collection_name.find().limit(10)
```

**注意**：将`your_collection_name`替换为实际的集合名称。

---

如果您在使用过程中遇到问题，可以随时咨询或查看MongoDB官方文档。