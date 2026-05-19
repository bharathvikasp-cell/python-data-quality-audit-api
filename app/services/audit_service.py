from sqlalchemy.orm import Session

from app.models.audit import AuditRun
from app.repositories.audit_repository import AuditRepository
from app.schemas.audit import AuditReport
from app.services.profiler import DataQualityProfiler


class AuditService:
    def __init__(self, db: Session):
        self.repository = AuditRepository(db)
        self.profiler = DataQualityProfiler()

    def audit_csv(self, filename: str, content: bytes) -> AuditRun:
        report: AuditReport = self.profiler.profile_csv(filename, content)
        audit = AuditRun(
            filename=filename,
            row_count=report.row_count,
            column_count=report.column_count,
            duplicate_rows=report.duplicate_rows,
            missing_cells=report.missing_cells,
            quality_score=report.quality_score,
            status=report.status,
            report=report.model_dump(),
        )
        return self.repository.create(audit)

    def list_runs(self, limit: int, offset: int) -> tuple[int, list[AuditRun]]:
        return self.repository.list(limit, offset)

    def get_run(self, audit_id: str) -> AuditRun | None:
        return self.repository.get(audit_id)
