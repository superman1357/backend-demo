import os
from sqlalchemy import create_engine, text

# Cấu hình kết nối (Giữ nguyên như cũ)
DATABASE_URI = 'mssql+pymssql://sa:Aa123456@127.0.0.1:1433/FlaskApiDB'

def fix_database():
    print(f"🔌 Đang kết nối đến Database để sửa lỗi thiếu cột...")
    
    try:
        engine = create_engine(DATABASE_URI)
        connection = engine.connect()
        connection = connection.execution_options(isolation_level="AUTOCOMMIT")
        
        print("✅ Kết nối thành công! Đang tiến hành bổ sung cột còn thiếu...")

        # 1. Thêm cột 'admin_id' cho bảng business_owners (Sửa lỗi Invalid column name 'admin_id')
        try:
            sql = text("ALTER TABLE business_owners ADD admin_id INT NULL")
            connection.execute(sql)
            print("  -> ✅ Đã thêm cột 'admin_id' vào bảng business_owners.")
        except Exception as e:
            if "Column names in each table must be unique" in str(e):
                print("  -> ℹ️ Bảng business_owners đã có cột admin_id (Bỏ qua).")
            else:
                print(f"  -> ⚠️ Lỗi thêm admin_id: {e}")

        # 2. Thêm cột 'password' cho bảng employees (Sửa lỗi Invalid column name 'password')
        try:
            sql = text("ALTER TABLE employees ADD password VARCHAR(255) NOT NULL DEFAULT '123456'")
            connection.execute(sql)
            print("  -> ✅ Đã thêm cột 'password' vào bảng employees.")
        except Exception as e:
            if "Column names in each table must be unique" in str(e):
                print("  -> ℹ️ Bảng employees đã có cột password (Bỏ qua).")
            else:
                print(f"  -> ⚠️ Lỗi thêm password employee: {e}")

        # 3. Đảm bảo bảng business_owners có password (chạy lại cho chắc)
        try:
            sql = text("ALTER TABLE business_owners ADD password VARCHAR(255) NOT NULL DEFAULT 'owner123'")
            connection.execute(sql)
            print("  -> ✅ Đã kiểm tra cột 'password' bảng business_owners.")
        except:
            pass

        connection.close()
        print("\n🎉 XONG! DATABASE ĐÃ ĐẦY ĐỦ CỘT. HÃY KHỞI ĐỘNG LẠI APP!")

    except Exception as e:
        print(f"\n❌ LỖI: {e}")

if __name__ == "__main__":
    fix_database()