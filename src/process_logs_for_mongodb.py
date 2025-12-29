#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志数据处理脚本 - 生成结构统一的"日志—故障"数据集
功能：
1. 读取格式化后的日志文件
2. 提取关键信息（时间戳、主机名、进程ID、日志级别、模块名、请求ID、消息内容等）
3. 识别并分类故障类型
4. 生成结构化数据，适合MongoDB存储
5. 支持批量处理多个测试用例
6. 优化数据结构，添加MongoDB索引字段和关系引用
"""

import os
import re
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Tuple

# 配置日志
logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('process_logs.log'),
                              logging.StreamHandler()])
logger = logging.getLogger(__name__)

# 故障类型定义及识别规则
FAULT_TYPES = {
    "database_error": {
        "patterns": [r"database", r"sql", r"mysql", r"dbapi", r"connection.*closed", r"timeout.*db"],
        "description": "数据库相关错误"
    },
    "permission_error": {
        "patterns": [r"permission", r"access denied", r"forbidden", r"unauthorized"],
        "description": "权限相关错误"
    },
    "connection_error": {
        "patterns": [r"connection", r"timeout", r"network", r"socket", r"refused", r"unreachable"],
        "description": "网络连接错误"
    },
    "resource_error": {
        "patterns": [r"resource", r"out of memory", r"disk full", r"no space", r"memory limit"],
        "description": "资源不足错误"
    },
    "configuration_error": {
        "patterns": [r"config", r"configuration", r"invalid.*setting", r"missing.*parameter"],
        "description": "配置错误"
    },
    "code_exception": {
        "patterns": [r"exception", r"traceback", r"error at line", r"unexpected.*error"],
        "description": "代码异常"
    },
    "service_error": {
        "patterns": [r"service.*down", r"failed.*start", r"crash", r"service.*unavailable"],
        "description": "服务错误"
    },
    "validation_error": {
        "patterns": [r"invalid.*input", r"validation", r"wrong.*format", r"invalid.*data"],
        "description": "数据验证错误"
    },
    "dependency_error": {
        "patterns": [r"dependency", r"missing.*dependency", r"failed.*dependency"],
        "description": "依赖错误"
    },
    "other_error": {
        "patterns": [r"error", r"fail", r"exception"],
        "description": "其他错误"
    }
}

# 日志行正则表达式模式
LOG_PATTERN = re.compile(r'^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6})\s+([\w.-]+)\s+(\d+)\s+([A-Z]+)\s+([\w.]+)\s+\[(.*?)\]\s+(.*)$')

class LogProcessor:
    """日志处理器类"""
    
    def __init__(self):
        self.fault_types = FAULT_TYPES
    
    def parse_log_line(self, log_line: str) -> Optional[Dict]:
        """解析单条日志行，提取关键信息"""
        match = LOG_PATTERN.match(log_line)
        if not match:
            logger.debug(f"无法解析日志行: {log_line}")
            return None
        
        timestamp_str, hostname, process_id, log_level, module, request_info, message = match.groups()
        
        # 解析时间戳
        try:
            timestamp = datetime.strptime(timestamp_str, '%Y-%m-%dT%H:%M:%S.%f')
        except ValueError:
            logger.debug(f"时间戳格式错误: {timestamp_str}")
            return None
        
        # 解析请求ID信息
        request_parts = request_info.split()
        request_id = request_parts[0] if request_parts else None
        user_id = request_parts[1] if len(request_parts) > 1 else None
        project_id = request_parts[2] if len(request_parts) > 2 else None
        
        return {
            "timestamp": timestamp,
            "hostname": hostname,
            "process_id": int(process_id),
            "log_level": log_level,
            "module": module,
            "request_id": request_id,
            "user_id": user_id,
            "project_id": project_id,
            "message": message.strip()
        }
    
    def classify_fault_type(self, log_entry: Dict) -> str:
        """根据日志内容分类故障类型"""
        message = log_entry.get("message", "").lower()
        module = log_entry.get("module", "").lower()
        
        # 只对ERROR级别的日志进行故障分类
        if log_entry.get("log_level") != "ERROR":
            return "normal"
        
        combined_text = f"{module} {message}"
        
        # 检查各种故障类型的模式
        for fault_type, config in self.fault_types.items():
            for pattern in config["patterns"]:
                if re.search(pattern, combined_text, re.IGNORECASE):
                    return fault_type
        
        return "unknown_error"
    
    def process_log_file(self, file_path: str, subsystem: str, test_case: str) -> Tuple[Dict, List[Dict]]:
        """处理单个日志文件，返回测试用例信息和日志条目列表"""
        logger.info(f"处理日志文件: {file_path}")
        
        log_entries = []
        error_entries = []
        fault_type_counts = {}
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    # 解析日志行
                    log_entry = self.parse_log_line(line)
                    if not log_entry:
                        continue
                    
                    # 分类故障类型
                    fault_type = self.classify_fault_type(log_entry)
                    log_entry["fault_type"] = fault_type
                    
                    # 添加测试用例信息
                    log_entry["subsystem"] = subsystem
                    log_entry["test_case"] = test_case
                    log_entry["log_line"] = line_num
                    
                    # 转换时间戳为字符串，方便JSON序列化
                    log_entry["timestamp"] = log_entry["timestamp"].isoformat()
                    
                    log_entries.append(log_entry)
                    
                    # 统计错误类型
                    if fault_type != "normal":
                        error_entries.append(log_entry)
                        fault_type_counts[fault_type] = fault_type_counts.get(fault_type, 0) + 1
        
        except Exception as e:
            logger.error(f"处理文件 {file_path} 时出错: {str(e)}")
            raise
        
        # 确定测试用例的主要故障类型
        primary_fault_type = max(fault_type_counts, key=fault_type_counts.get) if fault_type_counts else "no_error"
        
        # 生成测试用例信息（MongoDB优化格式）
        test_case_info = {
            "_id": f"{subsystem}_{test_case}",  # MongoDB主键格式
            "subsystem": subsystem,
            "test_case": test_case,
            "log_file": os.path.basename(file_path),
            "log_file_path": os.path.abspath(file_path),
            "total_logs": len(log_entries),
            "error_logs": len(error_entries),
            "primary_fault_type": primary_fault_type,
            "fault_type_distribution": fault_type_counts,
            "log_level_distribution": self._get_log_level_distribution(log_entries),
            "top_error_modules": self._get_top_error_modules(error_entries, 5),
            "time_range": self._get_time_range(log_entries),
            "processed_time": datetime.now().isoformat(),
            "metadata": {
                "source": "OpenStack Log",
                "format_version": "1.0",
                "processing_script": os.path.basename(__file__)
            }
        }
        
        return test_case_info, log_entries
    
    def _get_log_level_distribution(self, log_entries: List[Dict]) -> Dict[str, int]:
        """获取日志级别分布统计"""
        distribution = {}
        for entry in log_entries:
            level = entry.get("log_level", "UNKNOWN")
            distribution[level] = distribution.get(level, 0) + 1
        return distribution
    
    def _get_top_error_modules(self, error_entries: List[Dict], top_n: int = 5) -> List[Dict]:
        """获取错误最多的模块列表"""
        module_counts = {}
        for entry in error_entries:
            module = entry.get("module", "UNKNOWN")
            module_counts[module] = module_counts.get(module, 0) + 1
        
        # 排序并返回前N个模块
        sorted_modules = sorted(module_counts.items(), key=lambda x: x[1], reverse=True)[:top_n]
        return [{
            "module": module,
            "error_count": count
        } for module, count in sorted_modules]
    
    def _get_time_range(self, log_entries: List[Dict]) -> Dict[str, str]:
        """获取日志时间范围"""
        if not log_entries:
            return {"start_time": None, "end_time": None}
        
        # 假设时间戳已经是ISO格式的字符串
        timestamps = [entry.get("timestamp") for entry in log_entries if entry.get("timestamp")]
        if not timestamps:
            return {"start_time": None, "end_time": None}
        
        return {
            "start_time": min(timestamps),
            "end_time": max(timestamps)
        }
    
    def _calculate_fault_distribution(self, error_logs: List[Dict]) -> Dict[str, int]:
        """计算故障类型分布"""
        distribution = {}
        for entry in error_logs:
            # 先分类故障类型
            fault_type = self.classify_fault_type(entry)
            distribution[fault_type] = distribution.get(fault_type, 0) + 1
        return distribution
    
    def process_test_case(self, test_case_path: str, subsystem: str, output_dir: str) -> None:
        """处理单个测试用例"""
        test_case = os.path.basename(test_case_path)
        logger.info(f"处理测试用例: {test_case}")
        
        # 查找合并的日志文件
        combined_log_path = None
        log_files = []
        
        # 先查找合并的日志文件
        for root, dirs, files in os.walk(test_case_path):
            for file in files:
                if file.endswith("combined.formatted.log"):
                    combined_log_path = os.path.join(root, file)
                    break
                # 同时收集所有日志文件，以备需要合并时使用
                if file.endswith(".log") and "formatted" in file:
                    log_files.append(os.path.join(root, file))
            if combined_log_path:
                break
        
        if combined_log_path:
            # 处理合并的日志文件
            logger.info(f"使用合并的日志文件: {combined_log_path}")
            test_case_info, log_entries = self.process_log_file(combined_log_path, subsystem, test_case)
        elif log_files:
            # 合并所有日志文件
            logger.info(f"合并 {len(log_files)} 个日志文件")
            # 收集所有日志条目
            all_log_entries = []
            for log_file in log_files:
                try:
                    with open(log_file, 'r', encoding='utf-8') as f:
                        for line in f:
                            line = line.strip()
                            if not line:
                                continue
                            entry = self.parse_log_line(line)
                            if entry:
                                all_log_entries.append(entry)
                except Exception as e:
                    logger.error(f"处理日志文件 {log_file} 时出错: {e}")
                    continue
            
            if not all_log_entries:
                logger.warning(f"未解析到任何日志条目: {test_case_path}")
                return
            
            # 按时间戳排序日志条目
            all_log_entries.sort(key=lambda x: x.get("timestamp", ""))
            
            # 生成测试用例信息
            test_case_info = {
                "_id": f"{subsystem}_{test_case}",
                "test_case": test_case,
                "subsystem": subsystem,
                "total_logs": len(all_log_entries),
                "processed_at": datetime.now().isoformat()
            }
            
            # 计算时间范围
            time_range = self._get_time_range(all_log_entries)
            test_case_info.update(time_range)
            
            # 分类错误日志
            error_logs = [entry for entry in all_log_entries if entry.get("log_level") in ["ERROR", "CRITICAL"]]
            test_case_info["error_logs"] = len(error_logs)
            
            # 计算故障类型分布
            if error_logs:
                fault_type_distribution = self._calculate_fault_distribution(error_logs)
                test_case_info["fault_type_distribution"] = fault_type_distribution
                
                # 确定主要故障类型
                primary_fault_type = max(fault_type_distribution.items(), key=lambda x: x[1])[0]
                test_case_info["primary_fault_type"] = primary_fault_type
            else:
                test_case_info["fault_type_distribution"] = {}
                test_case_info["primary_fault_type"] = "no_error"
            
            log_entries = all_log_entries
        else:
            logger.warning(f"未找到任何日志文件: {test_case_path}")
            return
        
        # 创建输出目录
        subsystem_output_dir = os.path.join(output_dir, subsystem)
        os.makedirs(subsystem_output_dir, exist_ok=True)
        
        # 保存测试用例信息（MongoDB集合: test_cases）
        test_case_info_path = os.path.join(subsystem_output_dir, f"{test_case}_case_info.json")
        with open(test_case_info_path, 'w', encoding='utf-8') as f:
            json.dump(test_case_info, f, ensure_ascii=False, indent=2)
        
        # 保存日志条目（MongoDB集合: log_entries）
        log_entries_path = os.path.join(subsystem_output_dir, f"{test_case}_logs.json")
        # 为每个日志条目添加引用ID，便于MongoDB关联查询
        for entry in log_entries:
            entry["case_id"] = test_case_info["_id"]  # 添加测试用例引用
            # 可选：为每条日志生成唯一ID
            entry["log_entry_id"] = f"{subsystem}_{test_case}_{entry.get('log_line', 'unknown')}"
        
        with open(log_entries_path, 'w', encoding='utf-8') as f:
            json.dump(log_entries, f, ensure_ascii=False, indent=2)
        
        # 保存故障统计摘要（用于快速查询）
        fault_summary = self._generate_fault_summary(test_case_info, log_entries)
        fault_summary_path = os.path.join(subsystem_output_dir, f"{test_case}_fault_summary.json")
        with open(fault_summary_path, 'w', encoding='utf-8') as f:
            json.dump(fault_summary, f, ensure_ascii=False, indent=2)
        
        logger.info(f"测试用例 {test_case} 处理完成: {len(log_entries)} 条日志, 主要故障类型: {test_case_info['primary_fault_type']}")
    
    def batch_process(self, input_dir: str, output_dir: str, subsystem: str = None) -> None:
        """批量处理所有测试用例"""
        logger.info(f"开始批量处理，输入目录: {input_dir}")
        
        # 如果传入了子系统名称，直接处理该目录下的测试用例
        if subsystem:
            logger.info(f"处理子系统: {subsystem}")
            
            # 遍历所有测试用例
            for test_case in os.listdir(input_dir):
                test_case_path = os.path.join(input_dir, test_case)
                if not os.path.isdir(test_case_path):
                    continue
                
                self.process_test_case(test_case_path, subsystem, output_dir)
        else:
            # 遍历所有子系统
            for subsystem_name in os.listdir(input_dir):
                subsystem_path = os.path.join(input_dir, subsystem_name)
                if not os.path.isdir(subsystem_path):
                    continue
                
                logger.info(f"处理子系统: {subsystem_name}")
                
                # 遍历所有测试用例
                for test_case in os.listdir(subsystem_path):
                    test_case_path = os.path.join(subsystem_path, test_case)
                    if not os.path.isdir(test_case_path):
                        continue
                    
                    self.process_test_case(test_case_path, subsystem_name, output_dir)
        
        logger.info("批量处理完成")

    def _generate_fault_summary(self, test_case_info: Dict, log_entries: List[Dict]) -> Dict:
        """生成故障统计摘要"""
        """
        生成故障统计摘要，便于快速了解测试用例的故障情况
        格式符合MongoDB集合: fault_summaries 设计
        """
        fault_entries = [entry for entry in log_entries if entry.get("fault_type") != "normal"]
        
        # 按故障类型分组统计
        fault_by_type = {}
        for entry in fault_entries:
            fault_type = entry.get("fault_type", "unknown")
            if fault_type not in fault_by_type:
                fault_by_type[fault_type] = {
                    "count": 0,
                    "modules": {},
                    "sample_messages": [],
                    "time_distribution": []
                }
            
            fault_by_type[fault_type]["count"] += 1
            module = entry.get("module", "UNKNOWN")
            fault_by_type[fault_type]["modules"][module] = fault_by_type[fault_type]["modules"].get(module, 0) + 1
            
            # 保存最多3条示例错误消息
            if len(fault_by_type[fault_type]["sample_messages"]) < 3:
                fault_by_type[fault_type]["sample_messages"].append({
                    "message": entry.get("message", ""),
                    "timestamp": entry.get("timestamp"),
                    "log_line": entry.get("log_line")
                })
        
        return {
            "_id": f"fault_{test_case_info['_id']}",
            "case_id": test_case_info["_id"],
            "subsystem": test_case_info["subsystem"],
            "test_case": test_case_info["test_case"],
            "primary_fault_type": test_case_info["primary_fault_type"],
            "total_fault_entries": len(fault_entries),
            "fault_types_count": len(fault_by_type),
            "fault_details": fault_by_type,
            "processed_time": datetime.now().isoformat()
        }

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="日志数据处理脚本 - 生成结构统一的\"日志—故障\"数据集")
    parser.add_argument("--output-dir", required=True, help="输出目录，用于保存处理后的结构化数据")
    
    # 创建互斥参数组
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input-dir", help="输入目录，包含格式化后的日志数据")
    group.add_argument("--single-test", help="单独处理指定测试用例路径")
    
    parser.add_argument("--subsystem", default="unknown", help="指定子系统名称（当使用single-test或input-dir时）")
    parser.add_argument("--verbose", action="store_true", help="显示详细日志信息")
    
    args = parser.parse_args()
    
    # 设置详细日志级别
    if args.verbose:
        logger.setLevel(logging.DEBUG)
    
    # 创建输出目录
    os.makedirs(args.output_dir, exist_ok=True)
    
    # 初始化日志处理器
    processor = LogProcessor()
    
    if args.single_test:
        # 处理单个测试用例
        if os.path.isdir(args.single_test):
            test_case = os.path.basename(args.single_test)
            processor.process_test_case(args.single_test, args.subsystem, args.output_dir)
        else:
            logger.error(f"指定的测试用例路径不是有效的目录: {args.single_test}")
            return
    else:
        # 开始批量处理
        processor.batch_process(args.input_dir, args.output_dir, args.subsystem)
    
    # 生成数据处理报告
    logger.info(f"数据处理完成，结果保存在: {args.output_dir}")
    logger.info("\n处理总结:")
    logger.info(f"- 输入目录: {args.input_dir}")
    logger.info(f"- 输出目录: {args.output_dir}")
    logger.info(f"- MongoDB集合设计:")
    logger.info(f"  * test_cases: 测试用例基本信息")
    logger.info(f"  * log_entries: 原始日志条目，已结构化")
    logger.info(f"  * fault_summaries: 故障统计摘要")
    logger.info("\n数据结构已优化，适合直接导入MongoDB")

if __name__ == "__main__":
    main()