from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ColumnProfile(BaseModel):
    name: str
    inferred_type: str
    missing_count: int
    missing_percent: float
    unique_count: int


class AuditReport(BaseModel):
    filename: str
    row_count: int
    column_count: int
    duplicate_rows: int
    missing_cells: int
    quality_score: float = Field(ge=0, le=100)
    status: str
    recommendations: list[str]
    columns: list[ColumnProfile]


class AuditRunResponse(BaseModel):
    id: str
    filename: str
    row_count: int
    column_count: int
    duplicate_rows: int
    missing_cells: int
    quality_score: float
    status: str
    report: dict[str, Any]
    created_at: datetime

    model_config = {"from_attributes": True}


class PaginatedAuditRuns(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[AuditRunResponse]
