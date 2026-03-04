import sys
import time
import platform
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ---------- 第一步：必须在初始化SQLAlchemy之前完成所有配置 ----------
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqldb://dutong0321:okim1236@dutong0321.mysql.pythonanywhere-services.com/dutong0321$default"
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_recycle': 280}
# 必须明确设置以下选项以消除警告
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ---------- 第二步：初始化SQLAlchemy ----------
db = SQLAlchemy(app)

# 服务器启动时间
start_time = time.time()

# 定义User模型
class User(db.Model):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(120), nullable=False)

    def to_dict(self):
        """将User对象转换为字典"""
        return {
            'id': self.id,
            'username': self.username,
            'password': self.password
        }

# 创建数据库表（如果不存在）
with app.app_context():
    db.create_all()

# 返回Python系统信息和运行时长
@app.route("/api/system-info")
def get_system_info():
    uptime = time.time() - start_time
    return {
        "system": platform.system(),
        "system_version": platform.version(),
        "python_version": sys.version,
        "uptime_seconds": round(uptime, 2),
        "timestamp": int(time.time())
    }

# 查询所有用户的接口
@app.route("/api/users")
def get_all_users():
    try:
        # 查询数据库中的所有用户
        users = User.query.all()

        # 将用户对象列表转换为字典列表
        users_list = [user.to_dict() for user in users]

        return jsonify({
            "status": "success",
            "count": len(users_list),
            "users": users_list
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# 添加用户的接口
@app.route("/api/users", methods=["POST"])
def add_user():
    from flask import request
    try:
        # 获取请求数据
        data = request.get_json()
        if not data:
            return jsonify({
                "status": "error",
                "message": "No data provided"
            }), 400

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return jsonify({
                "status": "error",
                "message": "Username and password are required"
            }), 400

        # 检查用户名是否已存在
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({
                "status": "error",
                "message": "Username already exists"
            }), 400

        # 创建新用户
        new_user = User(username=username, password=password)
        db.session.add(new_user)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "User created successfully",
            "user": new_user.to_dict()
        })

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# 删除用户的接口
@app.route("/api/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    try:
        # 查找用户
        user = User.query.get(user_id)
        if not user:
            return jsonify({
                "status": "error",
                "message": "User not found"
            }), 404

        # 删除用户
        db.session.delete(user)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "User deleted successfully"
        })

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500