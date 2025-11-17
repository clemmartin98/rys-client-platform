"""Configuration settings using environment variables"""
import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    # Google Cloud Configuration
    google_cloud_project_id: str
    google_cloud_secret_name: str = "rys-service-account"
    google_cloud_secret_version: str = "latest"
    
    # BigQuery Configuration
    bigquery_project_id: str
    bigquery_dataset_id: str = "quarterhourly_data"
    bigquery_table_name: str = "all_communities"
    
    # Firestore Configuration
    firestore_project_id: str
    
    # OAuth Configuration (Auth0)
    auth0_domain: str
    auth0_client_id: str
    auth0_client_secret: str
    auth0_callback_url: str
    auth0_audience: str
    
    # Application Configuration
    app_secret_key: str
    app_env: str = "development"
    app_debug: bool = True
    
    # API Configuration
    api_base_url: str = "http://localhost:8000"
    frontend_url: str = "http://localhost:8080"
    
    # CORS
    cors_origins: str = "http://localhost:8080,http://localhost:3000"
    
    # Session Configuration
    session_secret: str
    session_cookie_name: str = "raysun_session"
    session_cookie_httponly: bool = True
    session_cookie_secure: bool = False
    session_cookie_samesite: str = "lax"
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS origins string to list"""
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    @property
    def bigquery_table_id(self) -> str:
        """Get full BigQuery table ID"""
        return f"{self.bigquery_project_id}.{self.bigquery_dataset_id}.{self.bigquery_table_name}"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

