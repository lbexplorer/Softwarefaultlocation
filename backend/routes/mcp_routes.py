from flask import Blueprint, jsonify, request
from models import log_entries, fault_summaries, test_cases
from bson import ObjectId

router = Blueprint('mcp', __name__)

# MCP接口：根据日志内容检索并推断可能的故障类型
@router.route('/api/mcp/infer_fault_type', methods=['POST'])
def infer_fault_type():
    data = request.get_json()
    log_content = data.get('log_content', '')
    
    if not log_content:
        return jsonify({'error': 'Missing log_content parameter'}), 400
    
    # 1. 根据日志内容搜索相关日志条目
    related_logs = list(log_entries.find(
        {'message': {'$regex': log_content, '$options': 'i'}},
        {'_id': 0, 'test_case': 1, 'subsystem': 1, 'level': 1, 'message': 1, 'timestamp': 1}
    ).limit(5))
    
    # 2. 提取相关测试用例
    test_cases_set = set(log['test_case'] for log in related_logs if 'test_case' in log)
    
    # 3. 获取这些测试用例的故障摘要
    related_faults = list(fault_summaries.find(
        {'test_case': {'$in': list(test_cases_set)}},
        {'_id': 0, 'test_case': 1, 'subsystem': 1, 'fault_type': 1, 'fault_description': 1}
    ))
    
    # 4. 统计故障类型
    fault_type_stats = {}
    for fault in related_faults:
        fault_type = fault.get('fault_type', 'Unknown')
        fault_type_stats[fault_type] = fault_type_stats.get(fault_type, 0) + 1
    
    # 5. 找出最可能的故障类型
    most_likely_fault_type = None
    max_count = 0
    for fault_type, count in fault_type_stats.items():
        if count > max_count:
            max_count = count
            most_likely_fault_type = fault_type
    
    return jsonify({
        'log_content': log_content,
        'related_logs': related_logs,
        'related_faults': related_faults,
        'fault_type_stats': fault_type_stats,
        'most_likely_fault_type': most_likely_fault_type,
        'confidence_score': max_count / len(related_faults) if related_faults else 0
    })

# MCP接口：根据指定故障类型获取相关日志数据
@router.route('/api/mcp/get_logs_by_fault_type', methods=['POST'])
def get_logs_by_fault_type():
    data = request.get_json()
    fault_type = data.get('fault_type', '')
    
    if not fault_type:
        return jsonify({'error': 'Missing fault_type parameter'}), 400
    
    # 1. 搜索具有指定故障类型的故障摘要
    related_faults = list(fault_summaries.find(
        {'fault_type': {'$regex': fault_type, '$options': 'i'}},
        {'_id': 0, 'test_case': 1, 'subsystem': 1}
    ))
    
    # 2. 提取相关测试用例
    test_cases_set = set(fault['test_case'] for fault in related_faults if 'test_case' in fault)
    
    # 3. 获取这些测试用例的日志
    related_logs = list(log_entries.find(
        {'test_case': {'$in': list(test_cases_set)}},
        {'_id': 0, 'test_case': 1, 'subsystem': 1, 'level': 1, 'message': 1, 'timestamp': 1}
    ).limit(20))
    
    return jsonify({
        'fault_type': fault_type,
        'related_faults_count': len(related_faults),
        'related_logs': related_logs,
        'test_cases_count': len(test_cases_set)
    })

# MCP接口：获取特定子系统的故障统计
@router.route('/api/mcp/get_subsystem_fault_stats', methods=['POST'])
def get_subsystem_fault_stats():
    data = request.get_json()
    subsystem = data.get('subsystem', '')
    
    if not subsystem:
        return jsonify({'error': 'Missing subsystem parameter'}), 400
    
    # 1. 获取该子系统的所有故障
    subsystem_faults = list(fault_summaries.find(
        {'subsystem': subsystem},
        {'_id': 0, 'fault_type': 1, 'fault_description': 1, 'test_case': 1}
    ))
    
    # 2. 统计故障类型
    fault_type_stats = {}
    for fault in subsystem_faults:
        fault_type = fault.get('fault_type', 'Unknown')
        fault_type_stats[fault_type] = fault_type_stats.get(fault_type, 0) + 1
    
    # 3. 获取该子系统的日志统计
    log_stats = list(log_entries.aggregate([
        {'$match': {'subsystem': subsystem}},
        {'$group': {'_id': '$level', 'count': {'$sum': 1}}}
    ]))
    
    return jsonify({
        'subsystem': subsystem,
        'total_faults': len(subsystem_faults),
        'fault_type_stats': fault_type_stats,
        'log_level_stats': log_stats,
        'sample_faults': subsystem_faults[:3]  # 返回前3个故障示例
    })
