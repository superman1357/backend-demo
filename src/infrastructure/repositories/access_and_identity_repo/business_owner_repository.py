from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_ 

# --- ĐOẠN SỬA QUAN TRỌNG NHẤT ---
# Tớ đã xóa chữ '_model' thừa ở tên thư mục
from infrastructure.models.access_and_identity.business_owner_model import BusinessOwnerModel

from domain.models.business_owner import BusinessOwner
from infrastructure.databases.mssql import session

class BusinessOwnerRepository:
    def __init__(self, session: Session = session):
        self.session = session

    def add(self, owner: BusinessOwner) -> BusinessOwnerModel:
        try:
            db_owner = BusinessOwnerModel(
                owner_name=owner.owner_name,
                phone_number=owner.phone_number,
                email=owner.email,
                account_status=owner.account_status,
                admin_id=owner.admin_id,
                plan_id=owner.plan_id,
                password=owner.password
            )
            self.session.add(db_owner)
            self.session.commit()
            self.session.refresh(db_owner)
            return db_owner
        except Exception as e:
            self.session.rollback()
            raise e

    def get_by_name(self, name_or_email: str) -> Optional[BusinessOwnerModel]:
        """Tìm theo Tên hoặc Email"""
        try:
            return self.session.query(BusinessOwnerModel).filter(
                or_(
                    BusinessOwnerModel.owner_name == name_or_email,
                    BusinessOwnerModel.email == name_or_email
                )
            ).first()
        except Exception as e:
            print(f"Lỗi tìm kiếm: {e}")
            return None

    def get_all(self) -> List[BusinessOwnerModel]:
        return self.session.query(BusinessOwnerModel).all()