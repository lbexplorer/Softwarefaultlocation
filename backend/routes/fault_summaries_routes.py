from flask import Blueprint, jsonify, request
from models import fault_summaries
from bson import ObjectId

router = Blueprint('fault_summaries', __name__)

# 获取所有故障摘要
@router.route('/api/fault_summaries', methods=['GET'])
def get_fault_summaries():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    skip = (page - 1) * limit
    
    # 支持按字段过滤
    filters = {}
    if 'subsystem' in request.args:
        filters['subsystem'] = request.args['subsystem']
    if 'message' in request.args:
        filters['description'] = {'$regex': request.args['message'], '$options': 'i'}
    
    summaries = list(fault_summaries.find(filters).skip(skip).limit(limit))
    total = fault_summaries.count_documents(filters)
    
    return jsonify({
        'data': summaries,
        'total': total,
        'page': page,
        'limit': limit
    })

# 获取单个故障摘要
@router.route('/api/fault_summaries/<id>', methods=['GET'])
def get_fault_summary(id):
    summary = fault_summaries.find_one({'_id': id})
    if not summary:
        return jsonify({'error': 'Fault summary not found'}), 404
    return jsonify(summary)

# 创建故障摘要
@router.route('/api/fault_summaries', methods=['POST'])
def create_fault_summary():
    data = request.get_json()
    result = fault_summaries.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

# 更新故障摘要
@router.route('/api/fault_summaries/<id>', methods=['PUT'])
def update_fault_summary(id):
    data = request.get_json()
    result = fault_summaries.update_one({'_id': id}, {'$set': data})
    if result.modified_count == 0:
        return jsonify({'error': 'Fault summary not found'}), 404
    return jsonify({'success': True})

# 删除故障摘要
@router.route('/api/fault_summaries/<id>', methods=['DELETE'])
def delete_fault_summary(id):
    result = fault_summaries.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Fault summary not found'}), 404
    return jsonify({'success': True})
