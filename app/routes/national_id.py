from fastapi import APIRouter, Depends, HTTPException
from app.security.auth import verify_api_key
from app.services.nid_service import NationalIDService

router = APIRouter()


@router.post("/national-id/validate")
def validate_national_id(
    national_id: str,
    api_key: str = Depends(verify_api_key)
):
    try:
        NationalIDService.validate(national_id)
        data = NationalIDService.extract(national_id)
        return {
            "valid": True,
            "data": data
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
