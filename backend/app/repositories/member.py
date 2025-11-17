"""Member repository with parameterized BigQuery queries"""
import uuid
from typing import List, Optional
from google.cloud import bigquery
from app.core.database import initialize_bigquery
from app.core.config import settings
from app.models.member import Member
import logging

logger = logging.getLogger(__name__)


class MemberRepository:
    """Repository for members with parameterized BigQuery queries"""
    
    def __init__(self):
        self.client = initialize_bigquery()
        self.table_name = "members"
        self.table_id = f"{settings.bigquery_project_id}.{settings.bigquery_dataset_id}.{self.table_name}"
    
    def get_by_ean(self, ean: str) -> Optional[Member]:
        """Get member by EAN using parameterized query"""
        query = f"""
        SELECT *
        FROM `{self.table_id}`
        WHERE ean = @ean
        LIMIT 1
        """
        
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("ean", "STRING", ean)
            ]
        )
        
        try:
            df = self.client.query(query, job_config=job_config).to_dataframe()
            if df.empty:
                return None
            return Member(**df.iloc[0].to_dict())
        except Exception as e:
            logger.error(f"Error retrieving member by EAN: {str(e)}", exc_info=True)
            return None
    
    def get_all_by_sharing_operation_id(self, sharing_operation_id: str) -> List[Member]:
        """Get all members by sharing operation ID using parameterized query"""
        query = f"""
        SELECT *
        FROM `{self.table_id}`
        WHERE sharing_operation_id = @sharing_operation_id
        ORDER BY ean ASC
        """
        
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("sharing_operation_id", "STRING", sharing_operation_id)
            ]
        )
        
        try:
            df = self.client.query(query, job_config=job_config).to_dataframe()
            return [Member(**row.to_dict()) for _, row in df.iterrows()]
        except Exception as e:
            logger.error(f"Error retrieving members: {str(e)}", exc_info=True)
            return []

