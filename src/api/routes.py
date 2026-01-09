from flask import Flask

# --- IMPORT CÁC CONTROLLER ---

# Nhóm 1: Quản lý Truy cập & Danh tính
from api.controllers.access_and_identity_control.administrator_controller import admin_bp
from api.controllers.access_and_identity_control.business_owner_controller import business_owner_bp
from api.controllers.access_and_identity_control.employee_controller import employee_bp
from api.controllers.access_and_identity_control.subscription_plan_controller import subscription_plan_bp
from api.controllers.auth_controller import auth_bp

# Nhóm 2: Quản lý Kho hàng (Inventory)
from api.controllers.inventory_control.product_controller import product_bp
from api.controllers.inventory_control.unit_controller import unit_bp
from api.controllers.inventory_control.supplier_controller import supplier_bp
from api.controllers.inventory_control.stock_import_controller import stock_import_bp
from api.controllers.inventory_control.stock_import_detail_controller import stock_import_detail_bp

# Nhóm 3: Bán hàng & Tài chính (Sale & Finance)
from api.controllers.sale_and_finance_control.customer_controller import customer_bp
from api.controllers.sale_and_finance_control.order_controller import order_bp
from api.controllers.sale_and_finance_control.order_detail_controller import order_detail_bp
from api.controllers.sale_and_finance_control.debt_controller import debt_bp
from api.controllers.sale_and_finance_control.payment_controller import payment_bp
from api.controllers.sale_and_finance_control.account_report_controller import account_report_bp

# Nhóm 4: AI Core
from api.controllers.ai_core_control.ai_assistant_controller import ai_assistant_bp
from api.controllers.ai_core_control.ai_draft_order_controller import ai_draft_order_bp

def register_routes(app: Flask):
    """
    Hàm đăng ký tất cả các Blueprint (Route) cho ứng dụng Flask.
    Đảm bảo tất cả API đều bắt đầu bằng tiền tố /api để đồng bộ với Frontend.
    """
    print("------------------------------------------------")
    print("🚀 Đang khởi tạo và đăng ký các đường dẫn API...")

    # 1. ĐĂNG KÝ LOGIN (Cực kỳ quan trọng)
    # Route này tạo ra link: http://127.0.0.1:9999/api/login
    app.register_blueprint(auth_bp, url_prefix='/api') 
    
    # 2. Nhóm Quản lý Truy cập & Danh tính
    app.register_blueprint(admin_bp, url_prefix='/api/administrators')
    app.register_blueprint(business_owner_bp, url_prefix='/api/business-owners')
    app.register_blueprint(employee_bp, url_prefix='/api/employees')
    app.register_blueprint(subscription_plan_bp, url_prefix='/api/subscription-plans')

    # 3. Nhóm Quản lý Kho hàng (Inventory)
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(unit_bp, url_prefix='/api/units')
    app.register_blueprint(supplier_bp, url_prefix='/api/suppliers')
    app.register_blueprint(stock_import_bp, url_prefix='/api/stock-imports')
    app.register_blueprint(stock_import_detail_bp, url_prefix='/api/stock-import-details')

    # 4. Nhóm Bán hàng & Tài chính (Sale & Finance)
    app.register_blueprint(customer_bp, url_prefix='/api/customers')
    app.register_blueprint(order_bp, url_prefix='/api/orders')
    app.register_blueprint(order_detail_bp, url_prefix='/api/order-details')
    app.register_blueprint(debt_bp, url_prefix='/api/debts')
    app.register_blueprint(payment_bp, url_prefix='/api/payments')
    app.register_blueprint(account_report_bp, url_prefix='/api/account-reports')

    # 5. Nhóm AI Core
    app.register_blueprint(ai_assistant_bp, url_prefix='/api/ai-assistants')
    app.register_blueprint(ai_draft_order_bp, url_prefix='/api/ai-draft-orders')

    print("✅ Đã đăng ký thành công tất cả Blueprints!")
    print("👉 API Đăng nhập hiện tại: http://127.0.0.1:9999/api/login")
    print("------------------------------------------------")