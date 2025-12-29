# Pip 配置问题解决方案

## 问题分析

通过检查pip配置和Python路径，发现以下问题：

1. **pip全局目标目录配置**：pip被设置了全局目标目录，导致所有包安装到自定义位置
   ```
   global.target='E:\environment\python\pipInstall'
   ```

2. **Python搜索路径不包含自定义安装目录**：Python只在默认的site-packages目录查找模块
   ```
   C:\Users\Administrator\python-sdk\python3.13.2\Lib\site-packages
   ```

3. **手动添加路径的临时解决方案**：之前我们通过在脚本中添加`sys.path.append('E:\environment\python\pipInstall')`来解决，但这是临时方案，每次编写新脚本都需要手动添加。

## 解决方案

### 方案一：移除pip全局目标目录配置（推荐）

这种方案让pip使用默认的安装行为，将包安装到Python的site-packages目录，是最简洁和可靠的解决方案。

#### 操作步骤：

1. **查看并修改全局pip配置文件**：
   ```bash
   # 查看全局pip配置文件位置
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -m pip config list -v
   ```
   
   输出显示全局配置文件位于：`C:\ProgramData\pip\pip.ini`

2. **修改全局pip配置文件**：
   ```bash
   # 编辑全局pip配置文件
   notepad C:\ProgramData\pip\pip.ini
   ```
   
   在打开的文件中，删除或注释掉`target`配置行：
   ```ini
   ; target = E:\environment\python\pipInstall
   ```
   
   （在INI文件中，分号`;`表示注释）

3. **验证修改是否生效**：
   ```bash
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -m pip config list -v
   ```
   
   确保不再显示`global.target`配置

4. **重新安装所需的包**：
   ```bash
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -m pip install pymongo
   ```

5. **验证包是否可以正常导入**：
   ```bash
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import pymongo; print('pymongo版本:', pymongo.__version__)"
   ```

### 方案二：将自定义安装目录添加到Python搜索路径

如果您希望保留pip的自定义安装目录，可以将该目录添加到Python的搜索路径中。

#### 方法A：设置PYTHONPATH环境变量

1. **打开系统环境变量设置**：
   - 右键点击"此电脑" → "属性" → "高级系统设置" → "环境变量"

2. **添加PYTHONPATH环境变量**：
   - 在"系统变量"中点击"新建"
   - 变量名：`PYTHONPATH`
   - 变量值：`E:\environment\python\pipInstall`
   - 点击"确定"保存

3. **重启终端**：
   - 关闭并重新打开所有终端窗口，让环境变量生效

4. **验证设置是否生效**：
   ```bash
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import sys; print('Python搜索路径:'); [print('-', p) for p in sys.path]"
   ```
   确保`E:\environment\python\pipInstall`出现在搜索路径中

#### 方法B：使用site模块配置

1. **创建sitecustomize.py文件**：
   ```bash
   # 确定site-packages目录
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import site; print('site-packages目录:', site.getsitepackages())"
   ```
   
   输出可能为：`['C:\Users\Administrator\python-sdk\python3.13.2\Lib\site-packages']`

2. **创建sitecustomize.py文件**：
   ```bash
   notepad C:\Users\Administrator\python-sdk\python3.13.2\Lib\site-packages\sitecustomize.py
   ```
   
   在文件中添加以下内容：
   ```python
   import sys
   sys.path.append('E:\environment\python\pipInstall')
   ```

3. **验证设置是否生效**：
   ```bash
   C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import sys; print('Python搜索路径:'); [print('-', p) for p in sys.path]"
   ```
   确保`E:\environment\python\pipInstall`出现在搜索路径中

## 验证解决方案

无论选择哪种方案，都可以通过以下命令验证：

```bash
# 验证pymongo可以直接导入
C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import pymongo; print('pymongo版本:', pymongo.__version__)"

# 验证新安装的包也可以直接导入
C:\Users\Administrator\python-sdk\python3.13.2\python.exe -m pip install requests
C:\Users\Administrator\python-sdk\python3.13.2\python.exe -c "import requests; print('requests版本:', requests.__version__)"
```

## 推荐方案

**推荐使用方案一**（移除pip全局目标目录配置），因为：

1. 符合Python的默认行为，减少潜在问题
2. 不需要额外的环境变量或配置文件
3. 与其他Python项目的兼容性更好
4. 避免了不同Python版本之间的包冲突

## 总结

通过以上解决方案，您可以解决pip安装包无法被Python自动找到的问题，不再需要在每个脚本中手动添加`sys.path.append()`语句。