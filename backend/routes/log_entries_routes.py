from flask import Blueprint, jsonify, request
from models import log_entries
from bson import ObjectId

router = Blueprint('log_entries', __name__)

# 获取所有日志条目
@router.route('/api/log_entries', methods=['GET'])
def get_log_entries():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    skip = (page - 1) * limit
    
    # 支持按字段过滤
    filters = {}
    if 'subsystem' in request.args:
        filters['subsystem'] = request.args['subsystem']
    if 'test_case' in request.args:
        filters['test_case'] = request.args['test_case']
    if 'level' in request.args:
        filters['log_level'] = request.args['level']
    if 'message' in request.args:
        filters['message'] = {'$regex': request.args['message'], '$options': 'i'}
    
    entries = list(log_entries.find(filters).skip(skip).limit(limit))
    total = log_entries.count_documents(filters)
    
    # Convert ObjectId to string for JSON serialization
    for entry in entries:
        entry['_id'] = str(entry['_id'])
    
    return jsonify({
        'data': entries,
        'total': total,
        'page': page,
        'limit': limit,
        'filters': filters
    })

# 获取单个日志条目
@router.route('/api/log_entries/<id>', methods=['GET'])
def get_log_entry(id):
    entry = log_entries.find_one({'_id': ObjectId(id)})
    if not entry:
        return jsonify({'error': 'Log entry not found'}), 404
    # Convert ObjectId to string for JSON serialization
    entry['_id'] = str(entry['_id'])
    return jsonify(entry)

# 创建日志条目
@router.route('/api/log_entries', methods=['POST'])
def create_log_entry():
    data = request.get_json()
    result = log_entries.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

# 更新日志条目
@router.route('/api/log_entries/<id>', methods=['PUT'])
def update_log_entry(id):
    data = request.get_json()
    result = log_entries.update_one({'_id': ObjectId(id)}, {'$set': data})
    if result.modified_count == 0:
        return jsonify({'error': 'Log entry not found'}), 404
    return jsonify({'success': True})

# 删除日志条目
@router.route('/api/log_entries/<id>', methods=['DELETE'])
def delete_log_entry(id):
    result = log_entries.delete_one({'_id': ObjectId(id)})
    if result.deleted_count == 0:
        return jsonify({'error': 'Log entry not found'}), 404
    return jsonify({'success': True})
