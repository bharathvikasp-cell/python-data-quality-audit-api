from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.schemas.audit import AuditRunResponse, PaginatedAuditRuns
from app.services.audit_service import AuditService

router = APIRouter(prefix="/audits", tags=["Data Quality Audits"])


@router.post(
    "/csv",
    response_model=AuditRunResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload and audit a CSV dataset",
    description="Profiles a CSV file for missing values, duplicates, inferred column types, quality score, and remediation recommendations.",
)
async def audit_csv(file: UploadFile = File(...), db: Session = Depends(get_db)) -> AuditRunResponse:
    content = await file.read()
    max_bytes = get_settings().max_upload_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail="Uploaded file exceeds configured size limit")

    try:
        return AuditService(db).audit_csv(file.filename or "upload.csv", content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("", response_model=PaginatedAuditRuns, summary="List audit runs")
def list_audits(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedAuditRuns:
    total, items = AuditService(db).list_runs(limit=limit, offset=offset)
    return PaginatedAuditRuns(total=total, limit=limit, offset=offset, items=items)


@router.get("/{audit_id}", response_model=AuditRunResponse, summary="Get a single audit run")
def get_audit(audit_id: str, db: Session = Depends(get_db)) -> AuditRunResponse:
    audit = AuditService(db).get_run(audit_id)
    if audit is None:
        raise HTTPException(status_code=404, detail="Audit run not found")
    return audit
