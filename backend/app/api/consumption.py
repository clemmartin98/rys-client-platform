"""Consumption data API endpoints"""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import Optional
from app.core.security import get_current_user_email
from app.repositories.consumption import ConsumptionRepository
from app.repositories.member import MemberRepository
from app.repositories.client import ClientRepository
from app.models.consumption import ConsumptionResponse, ConsumptionDataPoint, FrequencyEnum
from datetime import datetime

router = APIRouter(prefix="/consumption", tags=["consumption"])

# Security limits
MAX_RECORDS = 50000
DEFAULT_LIMIT = 10000
MAX_PERIOD_DAYS = 730


def validate_period(start_ts: str, end_ts: str) -> None:
    """Validate that the requested period is reasonable"""
    try:
        if 'T' in start_ts:
            start = datetime.fromisoformat(start_ts.replace('Z', '+00:00'))
        else:
            start = datetime.strptime(start_ts, '%Y-%m-%d')
            
        if 'T' in end_ts:
            end = datetime.fromisoformat(end_ts.replace('Z', '+00:00'))
        else:
            end = datetime.strptime(end_ts, '%Y-%m-%d')
        
        if start >= end:
            raise ValueError("start_ts must be before end_ts")
        
        period_days = (end - start).days
        if period_days > MAX_PERIOD_DAYS:
            raise ValueError(
                f"Requested period ({period_days} days) exceeds maximum "
                f"of {MAX_PERIOD_DAYS} days"
            )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("", response_model=ConsumptionResponse)
async def get_consumption_data(
    ean: str = Query(..., min_length=18, max_length=18),
    start_ts: str = Query(...),
    end_ts: str = Query(...),
    freq: FrequencyEnum = Query(...),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_RECORDS),
    email: str = Depends(get_current_user_email)
):
    """Get consumption data for authenticated user"""
    # Validate period
    validate_period(start_ts, end_ts)
    
    # Initialize repositories
    consumption_repo = ConsumptionRepository()
    member_repo = MemberRepository()
    client_repo = ClientRepository()
    
    # Get user's client to find sharing operation
    client = client_repo.get_by_email(email)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found"
        )
    
    # Get member to find sharing operation
    member = member_repo.get_by_ean(ean)
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member not found for EAN: {ean}"
        )
    
    # Get consumption data
    result = consumption_repo.get_consumption_data(
        sharing_operation=member.sharing_operation_id,
        start_ts=start_ts,
        end_ts=end_ts,
        freq=freq.value,
        ean=ean
    )
    
    if result.get("status") == "error":
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=result.get("error", "Error retrieving data")
        )
    
    # Apply limit
    raw_data = result.get("data", [])
    limit_applied = False
    
    if len(raw_data) > limit:
        raw_data = raw_data[:limit]
        limit_applied = True
    
    # Convert to ConsumptionDataPoint
    data_points = [ConsumptionDataPoint(**item) for item in raw_data]
    
    return ConsumptionResponse(
        ean=result.get("ean", ean),
        start_ts=result.get("start_ts", start_ts),
        end_ts=result.get("end_ts", end_ts),
        freq=result.get("freq", freq.value),
        sharing_operation=result.get("sharing_operation", member.sharing_operation_id),
        data=data_points,
        total_records=len(data_points),
        limit_applied=limit_applied
    )

