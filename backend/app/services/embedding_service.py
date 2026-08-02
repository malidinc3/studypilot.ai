from ollama import Client

from backend.app.core.config import EMBEDDING_MODEL, OLLAMA_HOST


class EmbeddingService:

    def __init__(self):
        self.client = Client(host=OLLAMA_HOST)
        self.model = EMBEDDING_MODEL

    def create_embedding(self, text: str) -> list[float]:

        return self.create_embeddings([text])[0]


    def create_embeddings(  
        self,
        texts: list[str],
    ) -> list[list[float]]:
        if not texts:
            raise ValueError(
                "Embedding oluşturmak için metin listesi boş olamaz."
            )

        cleaned_texts: list[str] = []

        for index, text in enumerate(texts):
            if not isinstance(text, str):
                raise TypeError(
                    f"{index}. öğe metin (str) olmalıdır."
                )

            cleaned_text = text.strip()

            if not cleaned_text:
                raise ValueError(
                    f"{index}. metin boş olamaz."
                )

            cleaned_texts.append(cleaned_text)

        response = self.client.embed(
            model=self.model,
            input=cleaned_texts,
        )

        embeddings = response.embeddings

        if len(embeddings) != len(cleaned_texts):
            raise RuntimeError(
                "Ollama, gönderilen metin sayısıyla eşleşen "
                "sayıda embedding döndürmedi."
            )

        return [
            list(embedding)
            for embedding in embeddings
        ]

    