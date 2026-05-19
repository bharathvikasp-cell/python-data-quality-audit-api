from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", summary="Service health check")
def health_check() -> dict[str, str]:
    return {"status": "healthy", "service": "python-data-quality-audit-api"}
