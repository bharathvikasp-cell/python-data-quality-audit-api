from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.audit import AuditRun


class AuditRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, audit: AuditRun) -> AuditRun:
        self.db.add(audit)
        self.db.commit()
        self.db.refresh(audit)
        return audit

    def list(self, limit: int, offset: int) -> tuple[int, list[AuditRun]]:
        total = self.db.query(AuditRun).count()
        stmt = select(AuditRun).order_by(AuditRun.created_at.desc()).limit(limit).offset(offset)
        return total, list(self.db.scalars(stmt).all())

    def get(self, audit_id: str) -> AuditRun | None:
        return self.db.get(AuditRun, audit_id)
