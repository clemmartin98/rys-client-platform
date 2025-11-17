"""Consumption repository with parameterized BigQuery queries"""
from typing import List, Optional, Dict, Any
from google.cloud import bigquery
import pandas as pd
import logging
from app.core.database import initialize_bigquery
from app.core.config import settings

logger = logging.getLogger(__name__)


class ConsumptionRepository:
    """Repository for accessing consumption data in BigQuery with parameterized queries"""
    
    def __init__(self):
        self.client = initialize_bigquery()
        self.table_id = settings.bigquery_table_id
    
    def get_consumption_data(
        self,
        sharing_operation: str,
        start_ts: str,
        end_ts: str,
        freq: str,
        ean: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Retrieve aggregated consumption data with full JSON structure.
        
        Uses parameterized queries for security and performance.
        Reference: https://docs.cloud.google.com/bigquery/docs/parameterized-queries
        
        Args:
            sharing_operation: Sharing operation code (e.g., 'ES0')
            start_ts: Start date (format: 'YYYY-MM-DD')
            end_ts: End date (format: 'YYYY-MM-DD')
            freq: Aggregation frequency (15MIN, HOUR, DAY, MONTH, YEAR)
            ean: Optional EAN code for filtering
            
        Returns:
            Dict with structure: {
                "ean": str | None,
                "start_ts": str,
                "end_ts": str,
                "freq": str,
                "sharing_operation": str,
                "data": [...],
                "total_records": int,
                "status": str
            }
        """
        # Build truncate expression based on frequency
        if freq == "15MIN":
            truncate_expr = """
                DATETIME_TRUNC(
                    DATETIME_SUB(
                        DATETIME(UTC_DateTime, "Europe/Brussels"),
                        INTERVAL MOD(EXTRACT(MINUTE FROM DATETIME(UTC_DateTime, "Europe/Brussels")), 15) MINUTE
                    ),
                    MINUTE
                )
            """
        elif freq == "YEAR":
            truncate_expr = 'DATETIME_TRUNC(DATETIME(UTC_DateTime, "Europe/Brussels"), YEAR)'
        else:
            truncate_expr = f'DATETIME_TRUNC(DATETIME(UTC_DateTime, "Europe/Brussels"), {freq})'

        # Build parameterized query
        query = f"""
        WITH brussels_data AS (
            SELECT
                {truncate_expr} AS brussels_datetime,
                UTC_DateTime,
                volume_type,
                volume_value
                {", ean" if ean else ""}
            FROM `{self.table_id}`
            WHERE sharing_operation = @sharing_operation
                {f"AND ean = @ean" if ean else ""}
        )
        SELECT
            brussels_datetime,
            MIN(UTC_DateTime) AS utc_datetime,
            volume_type,
            SUM(volume_value) AS volume_value
            {", ean" if ean else ""}
        FROM brussels_data
        WHERE brussels_datetime BETWEEN DATETIME(@start_ts) AND DATETIME(@end_ts)
        GROUP BY brussels_datetime, volume_type {", ean" if ean else ""}
        ORDER BY brussels_datetime, volume_type {", ean" if ean else ""}
        """
        
        # Prepare query parameters (parameterized for security)
        query_params = [
            bigquery.ScalarQueryParameter("sharing_operation", "STRING", sharing_operation),
            bigquery.ScalarQueryParameter("start_ts", "STRING", start_ts),
            bigquery.ScalarQueryParameter("end_ts", "STRING", end_ts),
        ]
        
        if ean:
            query_params.append(
                bigquery.ScalarQueryParameter("ean", "STRING", ean)
            )
        
        job_config = bigquery.QueryJobConfig(query_parameters=query_params)
        
        try:
            # Execute parameterized query
            df = self.client.query(query, job_config=job_config).to_dataframe()
            
            # Convert datetime columns to ISO string format
            if 'brussels_datetime' in df.columns and len(df) > 0:
                df['brussels_datetime'] = pd.to_datetime(df['brussels_datetime']).dt.strftime('%Y-%m-%dT%H:%M:%S')
            if 'utc_datetime' in df.columns and len(df) > 0:
                df['utc_datetime'] = pd.to_datetime(df['utc_datetime']).dt.strftime('%Y-%m-%dT%H:%M:%S')
            
            # Convert DataFrame to list of dicts
            data = df.to_dict('records')
            
            return {
                "ean": ean,
                "start_ts": start_ts,
                "end_ts": end_ts,
                "freq": freq,
                "sharing_operation": sharing_operation,
                "data": data,
                "total_records": len(data),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Error retrieving consumption data: {str(e)}", exc_info=True)
            return {
                "ean": ean,
                "start_ts": start_ts,
                "end_ts": end_ts,
                "freq": freq,
                "sharing_operation": sharing_operation,
                "data": [],
                "total_records": 0,
                "status": "error",
                "error": str(e)
            }
    
    def get_available_eans(self, sharing_operation: str) -> List[str]:
        """
        Get list of available EANs for an operation using parameterized query.
        
        Args:
            sharing_operation: Sharing operation code
            
        Returns:
            List of available EAN codes
        """
        query = f"""
        SELECT DISTINCT ean
        FROM `{self.table_id}`
        WHERE sharing_operation = @sharing_operation
        ORDER BY ean
        """
        
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("sharing_operation", "STRING", sharing_operation)
            ]
        )
        
        try:
            df = self.client.query(query, job_config=job_config).to_dataframe()
            return df['ean'].tolist()
        except Exception as e:
            logger.error(f"Error retrieving EANs: {str(e)}", exc_info=True)
            return []

