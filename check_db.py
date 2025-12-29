from pymongo import MongoClient
from bson import ObjectId
import json

# 创建MongoDB连接
client = MongoClient('localhost', 27017)
db = client['software_fault_location']

# 检查集合存在性
collections = db.list_collection_names()
print(f"数据库中的集合: {collections}")

# 检查每个集合中的数据数量
for collection in collections:
    count = db[collection].count_documents({})
    print(f"集合 {collection} 中的数据数量: {count}")
    
    # 显示前几条数据
    if count > 0:
        print(f"前3条数据样本:")
        for doc in db[collection].find().limit(3):
            # 转换ObjectId为字符串
            if '_id' in doc:
                doc['_id'] = str(doc['_id'])
            print(json.dumps(doc, ensure_ascii=False, indent=2))
            print("-" * 50)

# 关闭连接
client.close()
