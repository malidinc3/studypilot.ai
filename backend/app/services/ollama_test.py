from backend.app.services.embedding_service import EmbeddingService


embedding_service = EmbeddingService()

texts = [
    "Makine öğrenmesi verilerden örüntüler öğrenir.",
    "Derin öğrenme yapay sinir ağlarını kullanır.",
    "RAG ilgili belge parçalarını modele bağlam olarak verir.",
]

embeddings = embedding_service.create_embeddings(texts)

print(f"Metin sayısı: {len(texts)}")
print(f"Embedding sayısı: {len(embeddings)}")

for index, embedding in enumerate(embeddings):
    print(
        f"{index}. embedding boyutu: {len(embedding)}"
    )