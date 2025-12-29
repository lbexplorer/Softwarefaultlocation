from pymongo import MongoClient

print("测试MongoDB连接...")
try:
    client = MongoClient('localhost', 27017)
    db = client['software_fault_location']
    
    # 检查连接
    client.admin.command('ping')
    print("✓ MongoDB连接成功")
    
    # 查看数据库列表
    databases = client.list_database_names()
    print(f"可用数据库: {databases}")
    
    # 查看集合列表
    collections = db.list_collection_names()
    print(f"software_fault_location集合: {collections}")
    
except Exception as e:
    print(f"✗ MongoDB连接失败: {e}")
