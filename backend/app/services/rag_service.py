from backend.app.core.config import (
    RAG_SCORE_THRESHOLD,
    RAG_TOP_K,
)
from backend.app.services.database_service import (
    get_chunks_by_ids,
)
from backend.app.services.embedding_service import (
    EmbeddingService,
)
from backend.app.services.llm_service import (
    LLMService,
)
from backend.app.services.vector_service import (
    VectorService,
)


class RAGService:
    def __init__(self) -> None:
        self.embedding_service = EmbeddingService()
        self.vector_service = VectorService()
        self.llm_service = LLMService()

    def ask(
        self,
        question: str,
        limit: int = RAG_TOP_K,
        score_threshold: float = RAG_SCORE_THRESHOLD,
    ) -> dict:
        cleaned_question = question.strip()

        if not cleaned_question:
            raise ValueError(
                "Question cannot be empty."
            )

        if limit <= 0:
            raise ValueError(
                "Limit must be greater than zero."
            )

        try:
            query_embedding = (
                self.embedding_service.create_embedding(
                    cleaned_question
                )
            )

            vector_results = (
                self.vector_service.search_similar(
                    query_embedding=query_embedding,
                    limit=limit,
                    score_threshold=score_threshold,
                )
            )

            if not vector_results:
                return {
                    "question": cleaned_question,
                    "answer": (
                        "Bu bilgi yüklenen belgelerde "
                        "bulunamadı."
                    ),
                    "sources": [],
                }

            chunk_ids = []

            for result in vector_results:
                payload = result.payload

                if payload is None:
                    continue

                chunk_id = payload.get("chunk_id")

                if not isinstance(chunk_id, int):
                    continue

                chunk_ids.append(chunk_id)

            if not chunk_ids:
                return {
                    "question": cleaned_question,
                    "answer": (
                        "Bu bilgi yüklenen belgelerde "
                        "bulunamadı."
                    ),
                    "sources": [],
                }

            retrieved_chunks = get_chunks_by_ids(
                chunk_ids
            )

            scores_by_chunk_id = {}

            for result in vector_results:
                payload = result.payload

                if payload is None:
                    continue

                chunk_id = payload.get("chunk_id")

                if not isinstance(chunk_id, int):
                    continue

                scores_by_chunk_id[chunk_id] = result.score

            sources = []

            for chunk in retrieved_chunks:
                chunk_id = chunk["id"]

                source = {
                    "chunk_id": chunk_id,
                    "document_id": chunk["document_id"],
                    "page_number": chunk["page_number"],
                    "score": scores_by_chunk_id.get(
                        chunk_id
                    ),
                    "text": chunk["text"],
                }

                sources.append(source)

            if not sources:
                return {
                    "question": cleaned_question,
                    "answer": (
                        "Bu bilgi yüklenen belgelerde "
                        "bulunamadı."
                    ),
                    "sources": [],
                }

            answer = self.llm_service.generate_answer(
                question=cleaned_question,
                chunks=sources,
            )

            return {
                "question": cleaned_question,
                "answer": answer,
                "sources": sources,
            }

        finally:
            self.vector_service.client.close()