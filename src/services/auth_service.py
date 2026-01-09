import jwt
import datetime
from flask import current_app
from werkzeug.security import check_password_hash

class AuthService:
    def __init__(self, admin_repo, owner_repo, emp_repo):
        self.admin_repo = admin_repo
        self.owner_repo = owner_repo
        self.emp_repo = emp_repo

    def login(self, username, password):
        user = self.admin_repo.get_by_name(username)
        role = "admin"
        id_field = "admin_id"
        
        if not user:
            user = self.owner_repo.get_by_name(username)
            role = "owner"
            id_field = "owner_id"
            
        if not user:
            user = self.emp_repo.get_by_name(username)
            role = "employee"
            id_field = "employee_id"

        # KIỂM TRA MẬT KHẨU
        # Nếu mật khẩu trong DB là chữ thường (ví dụ: 123456), hãy đổi check_password_hash thành:
        # if user and user.password == password:
        if user and check_password_hash(user.password, password):
            user_id = getattr(user, id_field)
            
            payload = {
                'user_id': user_id,
                'role': role,
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
            }
            
            token = jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm="HS256")
            
            # Trả về cấu trúc mà Dashboard cần
            return {
                "token": token,
                "user": {
                    "id": user_id,
                    "name": username,
                    "role": role
                }
            }
            
        raise ValueError("Tài khoản hoặc mật khẩu không chính xác")