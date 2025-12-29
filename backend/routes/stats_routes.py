from flask import Blueprint, jsonify
from models import log_entries, fault_summaries, test_cases

router = Blueprint('stats', __name__)

# 获取总体数据统计
@router.route('/api/stats/overview', methods=['GET'])
def get_overview_stats():
    stats = {
        'total_logs': log_entries.count_documents({}),
        'total_faults': fault_summaries.count_documents({}),
        'total_test_cases': test_cases.count_documents({})
    }
    return jsonify(stats)

# 获取按级别统计的日志数量
@router.route('/api/stats/logs/by_level', methods=['GET'])
def get_logs_by_level():
    pipeline = [
        {'$group': {'_id': '$log_level', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}}
    ]
    result = list(log_entries.aggregate(pipeline))
    return jsonify(result)

# 获取按子系统统计的日志数量
@router.route('/api/stats/logs/by_subsystem', methods=['GET'])
def get_logs_by_subsystem():
    pipeline = [
        {'$group': {'_id': '$subsystem', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}}
    ]
    result = list(log_entries.aggregate(pipeline))
    return jsonify(result)

# 获取按测试用例统计的日志数量
@router.route('/api/stats/logs/by_test_case', methods=['GET'])
def get_logs_by_test_case():
    pipeline = [
        {'$group': {'_id': '$test_case', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}},
        {'$limit': 20}  # 限制返回前20个
    ]
    result = list(log_entries.aggregate(pipeline))
    return jsonify(result)

# 获取按故障类型统计的故障数量
@router.route('/api/stats/faults/by_type', methods=['GET'])
def get_faults_by_type():
    pipeline = [
        {'$group': {'_id': '$primary_fault_type', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}}
    ]
    result = list(fault_summaries.aggregate(pipeline))
    return jsonify(result)

# 获取按子系统统计的故障数量
@router.route('/api/stats/faults/by_subsystem', methods=['GET'])
def get_faults_by_subsystem():
    pipeline = [
        {'$group': {'_id': '$subsystem', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}}
    ]
    result = list(fault_summaries.aggregate(pipeline))
    return jsonify(result)

# 获取按测试用例统计的故障数量
@router.route('/api/stats/faults/by_test_case', methods=['GET'])
def get_faults_by_test_case():
    pipeline = [
        {'$group': {'_id': '$test_case', 'count': {'$sum': 1}}},
        {'$sort': {'count': -1}}
    ]
    result = list(fault_summaries.aggregate(pipeline))
    return jsonify(result)
