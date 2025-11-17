"""Database initialization for BigQuery and Firestore"""
import json
import logging
import tempfile
import os
from google.cloud import bigquery
from google.cloud import secretmanager
from google.oauth2 import service_account
import firebase_admin
from firebase_admin import credentials, firestore
from app.core.config import settings

logger = logging.getLogger(__name__)


def get_service_account_credentials():
    """Get service account credentials from Secret Manager"""
    try:
        client = secretmanager.SecretManagerServiceClient()
        name = f"projects/{settings.google_cloud_project_id}/secrets/{settings.google_cloud_secret_name}/versions/{settings.google_cloud_secret_version}"
        
        response = client.access_secret_version(request={"name": name})
        service_account_json = response.payload.data.decode("UTF-8")
        
        return json.loads(service_account_json)
    except Exception as e:
        logger.error(f"Error retrieving service account: {str(e)}", exc_info=True)
        raise


def initialize_bigquery():
    """Initialize BigQuery client with parameterized queries support"""
    try:
        service_account_info = get_service_account_credentials()
        
        credentials_obj = service_account.Credentials.from_service_account_info(
            service_account_info,
            scopes=['https://www.googleapis.com/auth/cloud-platform']
        )
        
        return bigquery.Client(
            credentials=credentials_obj,
            project=settings.bigquery_project_id
        )
    except Exception as e:
        logger.error(f"Error initializing BigQuery: {str(e)}", exc_info=True)
        raise


def initialize_firestore():
    """Initialize Firestore client"""
    try:
        service_account_info = get_service_account_credentials()
        
        # Use temporary file for credentials
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            json.dump(service_account_info, temp_file)
            temp_file_path = temp_file.name
        
        try:
            cred = credentials.Certificate(temp_file_path)
            
            try:
                firebase_admin.get_app()
            except ValueError:
                firebase_admin.initialize_app(cred)
            
            return firestore.client()
        finally:
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
                
    except Exception as e:
        logger.error(f"Error initializing Firestore: {str(e)}", exc_info=True)
        raise

