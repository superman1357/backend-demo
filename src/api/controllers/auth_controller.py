from flask import Blueprint, request, jsonify
from services.auth_service import AuthService
from infrastructure.repositories.access_and_identity_repo.administrator_repository import AdministratorRepository
from infrastructure.repositories.access_and_identity_repo.business_owner_repository import BusinessOwnerRepository
from infrastructure.repositories.access_and_identity_repo.employee_repository import EmployeeRepository
from infrastructure.databases.mssql import session
import logging

auth_bp = Blueprint('auth_bp', __name__)

# Khởi tạo Repo và Service
admin_repo = AdministratorRepository(session)
owner_repo = BusinessOwnerRepository(session)
emp_repo = EmployeeRepository(session)
auth_service = AuthService(admin_repo, owner_repo, emp_repo)

@auth_bp.route('/login', methods=['POST'])
def login_system():
    try:
        data = request.get_json(silent=True)
        
        # DEBUG: In ra Terminal để cậu xem Frontend gửi gì
        print(f"\n--- [DEBUG] Dữ liệu nhận được: {data} ---")

        if not data:
            return jsonify({"error": "Dữ liệu không đúng định dạng JSON"}), 400
            
        # Lấy username hoặc email (chấp nhận cả 2 tên gọi từ Frontend)
        username = data.get('username') or data.get('email')
        password = data.get('password')

        if not username or not password:
            return jsonify({"error": "Vui lòng nhập đầy đủ tài khoản và mật khẩu"}), 400

        # Gọi Service xử lý
        result = auth_service.login(username, password)
        return jsonify(result), 200

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 401
    except Exception as e:
        logging.error(f"Lỗi Login: {str(e)}")
        return jsonify({"error": "Lỗi hệ thống: " + str(e)}), 500