"""Client repository with parameterized Firestore queries"""
from typing import Optional, List
from google.cloud import firestore
from app.core.database import initialize_firestore
from app.models.client import Client
import logging

logger = logging.getLogger(__name__)


class ClientRepository:
    """Repository for clients with parameterized queries"""
    
    def __init__(self):
        self.db = initialize_firestore()
        self.collection_name = "clients"
    
    def get_by_email(self, email: str) -> Optional[Client]:
        """Get client by email using parameterized query"""
        try:
            docs = (
                self.db.collection(self.collection_name)
                .where("email", "==", email)
                .limit(1)
                .stream()
            )
            for doc in docs:
                data = doc.to_dict()
                data["id"] = doc.id
                return Client(**data)
            return None
        except Exception as e:
            logger.error(f"Error retrieving client by email: {str(e)}", exc_info=True)
            return None
    
    def get_by_ean(self, ean: str) -> List[Client]:
        """Get all clients with this EAN"""
        try:
            docs = (
                self.db.collection(self.collection_name)
                .where("ean", "==", ean)
                .stream()
            )
            clients = []
            for doc in docs:
                data = doc.to_dict()
                data["id"] = doc.id
                clients.append(Client(**data))
            return sorted(clients, key=lambda x: x.created_at)
        except Exception as e:
            logger.error(f"Error retrieving clients by EAN: {str(e)}", exc_info=True)
            return []
    
    def create(self, client: Client) -> str:
        """Create a new client"""
        try:
            client_dict = client.model_dump(exclude={"id"})
            doc_ref = self.db.collection(self.collection_name).add(client_dict)
            return doc_ref[1].id
        except Exception as e:
            logger.error(f"Error creating client: {str(e)}", exc_info=True)
            raise
    
    def update(self, client_id: str, updates: dict) -> bool:
        """Update a client"""
        try:
            doc_ref = self.db.collection(self.collection_name).document(client_id)
            doc_ref.update(updates)
            return True
        except Exception as e:
            logger.error(f"Error updating client: {str(e)}", exc_info=True)
            return False

