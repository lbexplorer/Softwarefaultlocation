from flask import Blueprint, jsonify, request
from models import test_cases
from bson import ObjectId

router = Blueprint('test_cases', __name__)

# 获取所有测试用例
@router.route('/api/test_cases', methods=['GET'])
def get_test_cases():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    skip = (page - 1) * limit
    
    # 支持按字段过滤
    filters = {}
    if 'message' in request.args:
        filters['description'] = {'$regex': request.args['message'], '$options': 'i'}
    
    cases = list(test_cases.find(filters).skip(skip).limit(limit))
    total = test_cases.count_documents(filters)
    
    return jsonify({
        'data': cases,
        'total': total,
        'page': page,
        'limit': limit
    })

# 获取单个测试用例
@router.route('/api/test_cases/<id>', methods=['GET'])
def get_test_case(id):
    case = test_cases.find_one({'_id': id})
    if not case:
        return jsonify({'error': 'Test case not found'}), 404
    return jsonify(case)

# 创建测试用例
@router.route('/api/test_cases', methods=['POST'])
def create_test_case():
    data = request.get_json()
    result = test_cases.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

# 更新测试用例
@router.route('/api/test_cases/<id>', methods=['PUT'])
def update_test_case(id):
    data = request.get_json()
    result = test_cases.update_one({'_id': id}, {'$set': data})
    if result.modified_count == 0:
        return jsonify({'error': 'Test case not found'}), 404
    return jsonify({'success': True})

# 删除测试用例
@router.route('/api/test_cases/<id>', methods=['DELETE'])
def delete_test_case(id):
    result = test_cases.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Test case not found'}), 404
    return jsonify({'success': True})

