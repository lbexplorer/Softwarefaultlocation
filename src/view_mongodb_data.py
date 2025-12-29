import sys
import logging
import os

# 添加项目的lib目录到Python搜索路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'lib')))

from pymongo import MongoClient

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def view_imported_data(host='localhost', port=27017, db_name='openstack_logs'):
    """
    查看导入到MongoDB的数据
    """
    try:
        # 连接到MongoDB
        client = MongoClient(host, port)
        logger.info(f"成功连接到MongoDB: {host}:{port}")
        
        # 获取数据库
        db = client[db_name]
        logger.info(f"使用数据库: {db_name}")
        
        # 获取所有集合
        collections = db.list_collection_names()
        logger.info(f"数据库中的集合: {collections}")
        
        # 查看每个集合的文档数量
        for collection_name in collections:
            collection = db[collection_name]
            doc_count = collection.count_documents({})
            logger.info(f"集合 {collection_name} 包含 {doc_count} 个文档")
            
            # 查看前5个文档的基本信息
            logger.info(f"集合 {collection_name} 的前5个文档:")
            docs = collection.find().limit(5)
            for i, doc in enumerate(docs, 1):
                # 打印文档的主要字段
                print(f"\n文档 {i}:")
                for key, value in doc.items():
                    if key != '_id':  # 不打印ObjectId
                        if isinstance(value, dict) or isinstance(value, list):
                            # 对于复杂类型，只打印类型和长度
                            print(f"  {key}: {type(value).__name__} ({len(value)} 个元素)")
                        else:
                            print(f"  {key}: {value}")
        
    except Exception as e:
        logger.error(f"查看数据时发生错误: {str(e)}")
    finally:
        # 关闭连接
        client.close()
        logger.info("MongoDB连接已关闭")

if __name__ == "__main__":
    # 从命令行参数获取配置（可选）
    import argparse
    
    parser = argparse.ArgumentParser(description="查看导入到MongoDB的数据")
    parser.add_argument('--host', default='localhost', help='MongoDB主机地址')
    parser.add_argument('--port', type=int, default=27017, help='MongoDB端口')
    parser.add_argument('--db-name', default='openstack_logs', help='数据库名称')
    
    args = parser.parse_args()
    
    # 查看数据
    view_imported_data(args.host, args.port, args.db_name)
