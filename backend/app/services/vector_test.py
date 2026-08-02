from backend.app.services.embedding_service import EmbeddingService
from backend.app.services.vector_service import VectorService


embedding_service = EmbeddingService()
vector_service = VectorService()

try:
    text = (
        "StudyPilot AI, öğrencilerin PDF belgeleriyle "
        "çalışmasını sağlar."
    )

    test_records = [
    {
        "point_id": 1,
        "text": "StudyPilot AI, PDF belgelerini analiz eder.",
        "chunk_id": 1,
        "document_id": 1,
        "page_number": 1,
    },
    {
        "point_id": 2,
        "text": "Python, yazılım geliştirmede kullanılan bir programlama dilidir.",
        "chunk_id": 2,
        "document_id": 1,
        "page_number": 2,
    },
    {
        "point_id": 3,
        "text": "Futbol maçlarında iki takım karşı karşıya gelir.",
        "chunk_id": 3,
        "document_id": 2,
        "page_number": 1,
    },
    ]

    for record in test_records:
        embedding = embedding_service.create_embedding(
            record["text"]
    )

    vector_service.store_embedding(
        point_id=record["point_id"],
        embedding=embedding,
        chunk_id=record["chunk_id"],
        document_id=record["document_id"],
        page_number=record["page_number"],
    )

   

    

finally:
    vector_service.client.close()