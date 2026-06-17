import json
from typing import Sequence

import numpy as np
import google.generativeai as genai
from sqlalchemy.orm import Session

from app.config import settings
from app.models import DocumentChunk


class RAGService:

    def __init__(self):

        if not settings.google_api_key:
            raise ValueError("GOOGLE_API_KEY is not configured")

        genai.configure(
            api_key=settings.google_api_key
        )

        self.model = genai.GenerativeModel(
            settings.gemini_model
        )

    def embed_text(self, text: str) -> list[float]:

        try:

            result = genai.embed_content(
                model=settings.embedding_model,
                content=text,
                task_type="retrieval_document"
            )

            return result["embedding"]

        except Exception as e:

            print("Embedding Error:", e)

            vector = np.zeros(768)

            words = text.lower().split()

            for i, word in enumerate(words):
                vector[i % 768] += sum(ord(c) for c in word)

            return vector.tolist()

    def find_relevant_chunks(
        self,
        db: Session,
        query_embedding: Sequence[float]
    ) -> list[DocumentChunk]:

        chunks = db.query(
            DocumentChunk
        ).all()

        if not chunks:
            return []

        query_vec = np.array(
            query_embedding,
            dtype=np.float32
        )

        scored = []

        for chunk in chunks:

            try:

                chunk_vec = np.array(
                    json.loads(
                        chunk.embedding_json
                    ),
                    dtype=np.float32
                )

                denom = (
                    np.linalg.norm(query_vec)
                    * np.linalg.norm(chunk_vec)
                )

                score = (
                    float(
                        np.dot(
                            query_vec,
                            chunk_vec
                        ) / denom
                    )
                    if denom
                    else 0.0
                )

                scored.append(
                    (score, chunk)
                )

            except Exception:
                continue

        scored.sort(
            key=lambda x: x[0],
            reverse=True
        )

        return [
            chunk
            for _, chunk in scored[: settings.rag_top_k]
        ]

    def generate_answer(
        self,
        user_message: str,
        context_chunks: list[DocumentChunk],
        history: list[dict]
    ) -> str:

        context = "\n\n".join(
            [
                f"Resume Source: {c.source}\n{c.chunk_text}"
                for c in context_chunks
            ]
        )

        prompt = f"""
You are an AI Resume Screening Assistant.

Rules:

1. Answer ONLY from the resumes provided.
2. Mention candidate names whenever possible.
3. Use resume information to answer questions.
4. If information is unavailable, say:
Information not found in the uploaded resumes.
5. When listing candidates, include all matching candidates.

Resume Data:
{context}

Question:
{user_message}
"""

        try:

            response = self.model.generate_content(
                prompt
            )

            if (
                response
                and hasattr(response, "text")
                and response.text
            ):
                return response.text

            return (
                "Information not found in the uploaded resumes."
            )

        except Exception as e:

            return (
                f"Gemini Error: {str(e)}"
            )