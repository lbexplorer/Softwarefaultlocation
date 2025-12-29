import os
import sys
import json
import logging
import argparse

# 添加项目的lib目录到Python搜索路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'lib')))



from pymongo import MongoClient

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MongoDBImporter:
    def __init__(self, host='localhost', port=27017, db_name='software_fault_location'):
        """初始化MongoDB连接"""
        try:
            self.client = MongoClient(host, port)
            self.db = self.client[db_name]
            logger.info(f"成功连接到MongoDB: {host}:{port}")
            logger.info(f"使用数据库: {db_name}")
        except Exception as e:
            logger.error(f"连接MongoDB失败: {e}")
            raise
    
    def import_data(self, data_dir):
        """导入结构化数据到MongoDB"""
        # 确保数据目录存在
        if not os.path.exists(data_dir):
            logger.error(f"数据目录不存在: {data_dir}")
            return False
        
        # 获取所有子系统目录
        subsystems = [d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))]
        
        if not subsystems:
            logger.warning(f"数据目录中没有子系统目录: {data_dir}")
            return False
        
        logger.info(f"找到子系统: {', '.join(subsystems)}")
        
        # 遍历每个子系统
        for subsystem in subsystems:
            subsystem_dir = os.path.join(data_dir, subsystem)
            logger.info(f"开始处理子系统: {subsystem}")
            
            # 获取所有测试用例文件
            files = [f for f in os.listdir(subsystem_dir) if f.endswith('.json')]
            
            if not files:
                logger.warning(f"子系统目录中没有JSON文件: {subsystem_dir}")
                continue
            
            # 按测试用例分组
            test_cases = {}
            for file in files:
                test_case_name = file.split('_')[0]
                if test_case_name not in test_cases:
                    test_cases[test_case_name] = []
                test_cases[test_case_name].append(file)
            
            logger.info(f"找到{len(test_cases)}个测试用例")
            
            # 处理每个测试用例
            for test_case, test_files in test_cases.items():
                logger.info(f"处理测试用例: {test_case}")
                
                # 处理三种类型的文件
                for file in test_files:
                    file_path = os.path.join(subsystem_dir, file)
                    file_type = '_'.join(file.split('_')[1:]).replace('.json', '')
                    
                    try:
                        # 读取JSON文件
                        with open(file_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                        
                        # 根据文件类型导入到相应的集合
                        if 'case_info' in file_type:
                            # 添加子系统信息
                            data['subsystem'] = subsystem
                            self.db.test_cases.insert_one(data)
                            logger.info(f"  导入测试用例信息: {file}")
                        elif 'fault_summary' in file_type:
                            # 添加子系统和测试用例信息
                            data['subsystem'] = subsystem
                            data['test_case'] = test_case
                            self.db.fault_summaries.insert_one(data)
                            logger.info(f"  导入故障摘要: {file}")
                        elif 'logs' in file_type:
                            # 日志文件可能包含多个条目
                            if isinstance(data, list):
                                # 添加子系统和测试用例信息到每条日志
                                for log_entry in data:
                                    log_entry['subsystem'] = subsystem
                                    log_entry['test_case'] = test_case
                                self.db.log_entries.insert_many(data)
                                logger.info(f"  导入日志条目: {file} ({len(data)}条)")
                            else:
                                logger.warning(f"  日志文件格式不正确(不是列表): {file}")
                        else:
                            logger.warning(f"  未知文件类型: {file}")
                    
                    except Exception as e:
                        logger.error(f"  处理文件失败: {file} - {e}")
        
        logger.info("数据导入完成")
        return True
    
    def close(self):
        """关闭MongoDB连接"""
        self.client.close()
        logger.info("MongoDB连接已关闭")

def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='导入结构化数据到MongoDB')
    # 获取默认数据目录路径（相对于脚本所在目录）
    default_data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
    parser.add_argument('--data-dir', default=default_data_dir, help='结构化数据目录路径')
    parser.add_argument('--host', default='localhost', help='MongoDB主机地址')
    parser.add_argument('--port', type=int, default=27017, help='MongoDB端口')
    parser.add_argument('--db-name', default='software_fault_location', help='MongoDB数据库名称')
    
    args = parser.parse_args()
    
    try:
        # 创建导入器
        importer = MongoDBImporter(args.host, args.port, args.db_name)
        
        # 导入数据
        success = importer.import_data(args.data_dir)
        
        # 关闭连接
        importer.close()
        
        if success:
            logger.info("所有数据导入成功")
        else:
            logger.error("数据导入失败")
            exit(1)
            
    except Exception as e:
        logger.error(f"程序执行失败: {e}")
        exit(1)

if __name__ == "__main__":
    main()