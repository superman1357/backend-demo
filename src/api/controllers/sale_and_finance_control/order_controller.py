from flask import Blueprint, request, jsonify
from api.middlewares.auth_middleware import token_required 
from infrastructure.repositories.sale_and_finance_repo.order_repository import OrderRepository
from services.sale_and_finance_service.order_service import OrderService
from infrastructure.databases.mssql import session

order_bp = Blueprint('order_bp', __name__)

repo = OrderRepository(session)
service = OrderService(repo)

@order_bp.route('/', methods=['POST'])
@token_required # Middleware này sẽ giải mã token và gắn ID vào request
def post_order():
    """
    Tạo đơn hàng
    ---
    tags: [Orders]
    security: [{BearerAuth: []}]
    parameters:
      - in: body
        name: body
        schema:
          properties:
            customer_id: {type: integer, example: 1}
            # employee_id: Không cần gửi từ body nữa vì lấy từ token
            payment_method: {type: string, example: "Cash"}
            items:
              type: array
              items:
                type: object
                properties:
                  product_id: {type: integer, example: 1}
                  unit_id: {type: integer, example: 1}
                  quantity: {type: integer, example: 2}
                  unit_price: {type: number, example: 50000}
    responses:
      201: {description: "Thành công"}
    """
    try:
        data = request.get_json()
        
        # --- ĐOẠN CODE ĐÃ SỬA ---
        # 1. Lấy ID nhân viên đang đăng nhập (được middleware token_required gắn vào)
        current_emp_id = request.current_user_id 
        
        # 2. Truyền đủ 2 tham số cho service
        result = service.create_order(data, current_emp_id)
        # ------------------------

        return jsonify({
            "message": "Tạo đơn thành công", 
            "order_id": result.order_id,
            "total_amount": float(result.total_amount)
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400