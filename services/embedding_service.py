from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class EmbeddingService:

    def embed(self, texts):

        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=texts
        )

        return [e.embedding for e in response.data]