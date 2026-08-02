from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, ScoredPoint

from backend.app.core.config import (
    QDRANT_COLLECTION_NAME,
    QDRANT_STORAGE_PATH,
)


class VectorService:
    def __init__(self) -> None:
        self.client = QdrantClient(
            path=str(QDRANT_STORAGE_PATH),
        )
        self.collection_name = QDRANT_COLLECTION_NAME

    def ensure_collection(
        self,
        vector_size: int,
    ) -> None:
        if vector_size <= 0:
            raise ValueError(
                "Vector size must be greater than zero."
            )

        collection_exists = self.client.collection_exists(
            collection_name=self.collection_name,
        )

        if collection_exists:
            return

        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE,
            ),
        )    
    def store_embedding(
        self,
        point_id: int,
        embedding: list[float],
        chunk_id: int,
        document_id: int,
        page_number: int,
    ) -> None:
        if not embedding:
            raise ValueError("Embedding cannot be empty")

        if (
            point_id <= 0
            or chunk_id <= 0
            or document_id <= 0
            or page_number <= 0
        ):
            raise ValueError("IDs and page number must be greater than zero.")          

        self.ensure_collection(
            vector_size=len(embedding),
        )

        point = PointStruct(
            id=point_id,
            vector=embedding,
            payload={
                "chunk_id": chunk_id,
                "document_id": document_id,
                "page_number": page_number, 
            },
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=[point],
            wait=True,
        )  

    def search_similar(
    self,
    query_embedding: list[float],
    limit: int = 5,
    score_threshold: float = 0.57,
) -> list[ScoredPoint]:
        if not query_embedding:
            raise ValueError(
                "Query embedding cannot be empty."
            )

        if limit <= 0:
            raise ValueError(
                "Limit must be greater than zero."
            )

        response = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding,
            limit=limit,
            score_threshold=score_threshold,
            with_payload=True,
            with_vectors=False,
        )

        return response.points
       

        


        