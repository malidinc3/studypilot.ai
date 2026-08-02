from ollama import Client

from backend.app.core.config import (
    LLM_MODEL,
    OLLAMA_HOST,
)


class LLMService:
    def __init__(self) -> None:
        self.client = Client(
            host=OLLAMA_HOST,
        )
        self.model = LLM_MODEL

    def build_context(
        self,
        chunks: list[dict],
    ) -> str:
        if not chunks:
            raise ValueError(
                "Context chunks cannot be empty."
            )

        context_parts = []
        source_number = 1

        for chunk in chunks:
            document_id = chunk["document_id"]
            page_number = chunk["page_number"]
            text = chunk["text"]

            context_part = (
                f"[Kaynak {source_number} | "
                f"Belge {document_id} | "
                f"Sayfa {page_number}]\n"
                f"{text}"
            )

            context_parts.append(context_part)
            source_number += 1

        context = "\n\n".join(context_parts)

        return context

    def generate_answer(
        self,
        question: str,
        chunks: list[dict],
    ) -> str:
        cleaned_question = question.strip()

        if not cleaned_question:
            raise ValueError(
                "Question cannot be empty."
            )

        context = self.build_context(
            chunks
        )

        system_message = (
            "You are StudyPilot AI, a document question-answering assistant. "
            "Answer the user's question using only the provided document excerpts. "
            "Do not use outside knowledge. "
            "Do not reverse, alter, or invent relationships stated in the excerpts. "
            "If the answer is not supported by the excerpts, say: "
            "'This information was not found in the uploaded documents.' "
            "Answer in the same language as the user's question. "
            "Keep the answer clear, direct, and concise."
        )

        user_message = (
            "Aşağıdaki belge parçalarını kullanarak "
            "soruyu cevapla.\n\n"
            f"BELGE PARÇALARI:\n{context}\n\n"
            f"SORU:\n{cleaned_question}"
        )

        response = self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_message,
                },
                {
                    "role": "user",
                    "content": user_message,
                },
            ],
            stream=False,
            options={
                "temperature": 0.0,
            },
        )

        answer = response.message.content.strip()

        if not answer:
            raise RuntimeError(
                "LLM returned an empty answer."
            )

        return answer