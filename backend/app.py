from flask import Flask, jsonify, request
from flask_cors import CORS
import json

# 导入数据库模型
from models import JSONEncoder

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 设置JSON编码器
app.json_encoder = JSONEncoder

# 健康检查接口
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'API is running'})

# 导入路由
from routes import alldocs

# 注册所有路由蓝图
for router in alldocs:
    app.register_blueprint(router)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
