from fastapi import APIRouter, status

router = APIRouter(prefix="/health", tags=["Health"])


@router.get(
    path="/live",
    status_code=status.HTTP_200_OK,
    summary="Check application liveness",
    description="Verify that the application is running and responsive",
)
async def liveness() -> dict[str, str]:
    return {"status": "ok"}
