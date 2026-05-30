import math
from collections import Counter

from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext
from app.retrieval.keyword_retriever import chunk_search_text, tokenize


class BM25Retriever:
    def __init__(self, chunks: list[RetrievedChunk], *, k1: float = 1.5, b: float = 0.75) -> None:
        self.chunks = chunks
        self.k1 = k1
        self.b = b
        self._tokenized_docs = [tokenize(chunk_search_text(chunk)) for chunk in chunks]
        self._term_counts = [Counter(tokens) for tokens in self._tokenized_docs]
        self._doc_lengths = [len(tokens) for tokens in self._tokenized_docs]
        self._average_doc_length = sum(self._doc_lengths) / max(1, len(self._doc_lengths))
        self._document_frequency = self._build_document_frequency()

    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        query_terms = tokenize(query)
        if not query_terms:
            return []

        raw_scores: list[tuple[RetrievedChunk, float]] = []
        for index, chunk in enumerate(self.chunks):
            score = self._score_document(query_terms, index)
            if score > 0:
                raw_scores.append((chunk, score))

        if not raw_scores:
            return []

        max_score = max(score for _, score in raw_scores) or 1.0
        scored = [
            RetrievedChunk(
                chunk_id=chunk.chunk_id,
                text=chunk.text,
                metadata=chunk.metadata,
                semantic_score=round(score / max_score, 4),
            )
            for chunk, score in raw_scores
        ]
        return sorted(scored, key=lambda item: item.semantic_score, reverse=True)[:limit]

    def _build_document_frequency(self) -> dict[str, int]:
        frequencies: dict[str, int] = {}
        for tokens in self._tokenized_docs:
            for token in set(tokens):
                frequencies[token] = frequencies.get(token, 0) + 1
        return frequencies

    def _score_document(self, query_terms: list[str], doc_index: int) -> float:
        term_counts = self._term_counts[doc_index]
        doc_length = self._doc_lengths[doc_index]
        total_docs = len(self.chunks)
        score = 0.0
        for term in query_terms:
            term_frequency = term_counts.get(term, 0)
            if term_frequency == 0:
                continue
            document_frequency = self._document_frequency.get(term, 0)
            inverse_document_frequency = math.log(
                1 + (total_docs - document_frequency + 0.5) / (document_frequency + 0.5)
            )
            denominator = term_frequency + self.k1 * (
                1 - self.b + self.b * doc_length / max(1.0, self._average_doc_length)
            )
            score += inverse_document_frequency * (term_frequency * (self.k1 + 1)) / denominator
        return score
