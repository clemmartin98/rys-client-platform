"""FastAPI dependencies"""
from app.repositories.consumption import ConsumptionRepository
from app.repositories.member import MemberRepository
from app.repositories.client import ClientRepository


def get_consumption_repository() -> ConsumptionRepository:
    """Get consumption repository instance"""
    return ConsumptionRepository()


def get_member_repository() -> MemberRepository:
    """Get member repository instance"""
    return MemberRepository()


def get_client_repository() -> ClientRepository:
    """Get client repository instance"""
    return ClientRepository()

