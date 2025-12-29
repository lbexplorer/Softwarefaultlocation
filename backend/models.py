from pymongo import MongoClient
from bson import ObjectId
import json
import os

# MongoDB连接配置
mongo_host = os.environ.get('MONGODB_HOST', 'localhost')
mongo_port = int(os.environ.get('MONGODB_PORT', 27017))
mongo_db = os.environ.get('MONGODB_DATABASE', 'software_fault_location')

client = MongoClient(mongo_host, mongo_port)
db = client[mongo_db]

# 集合引用
test_cases = db['test_cases']
fault_summaries = db['fault_summaries']
log_entries = db['log_entries']

# JSON序列化辅助函数
class JSONEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, ObjectId):
            return str(o)
        return super(JSONEncoder, self).default(o)
