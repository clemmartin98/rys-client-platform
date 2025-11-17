"""Consumption data models"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum


class FrequencyEnum(str, Enum):
    """Available aggregation frequencies"""
    MINUTES_15 = "15MIN"
    HOURLY = "HOUR"
    DAILY = "DAY"
    MONTHLY = "MONTH"
    YEARLY = "YEAR"


class VolumeTypeEnum(str, Enum):
    """Energy volume types"""
    RESIDUAL_OFF_TAKE = "residual_off_take"
    SHARED_CONSUMPTION = "shared_consumption"
    SHARED_INJECTION = "shared_injection"
    RESIDUAL_INJECTION = "residual_injection"
    PEAK = "peak"


class ConsumptionDataPoint(BaseModel):
    """Single consumption data point"""
    brussels_datetime: str = Field(..., description="Date/time in Brussels timezone (ISO format)")
    utc_datetime: str = Field(..., description="Date/time in UTC (ISO format)")
    volume_type: str = Field(..., description="Volume type")
    volume_value: float = Field(..., description="Volume value")
    ean: Optional[str] = Field(None, description="EAN code")


class ConsumptionResponse(BaseModel):
    """Consumption data response"""
    ean: Optional[str] = None
    start_ts: str
    end_ts: str
    freq: str
    sharing_operation: str
    data: list[ConsumptionDataPoint]
    total_records: int
    status: str = "success"

