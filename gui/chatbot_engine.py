"""
=========================================================
ALIS Chatbot Engine
=========================================================

Bridge between the GUI and the Phase 1 NLP engine.
"""

from src.dataset_loader import load_dataset
from src.preprocessing import preprocess_text
from src.vectorizer import (
    create_vectorizer,
    fit_vectorizer,
    transform_query
)
from src.retrieval import retrieve_record


class ChatbotEngine: 

    def __init__(self):

        print("Loading Knowledge Base...")

        self.dataset = load_dataset()

        questions = (
            self.dataset["question_primary"].fillna("")
            + " "
            + self.dataset["question_alt"].fillna("")
            + " "
            + self.dataset["terminology_note"].fillna("")
        )

        questions = questions.apply(preprocess_text)

        self.vectorizer = create_vectorizer()

        self.tfidf_matrix = fit_vectorizer(
            self.vectorizer,
            questions
        )

        print("Knowledge Base Loaded Successfully.")

    # ======================================================
    # Dataset Helper Methods
    # ======================================================

    def get_categories(self):

        return sorted(
            self.dataset["category"]
            .dropna()
            .unique()
            .tolist()
        )

    def get_questions_by_category(self, category):

        rows = self.dataset[
            self.dataset["category"] == category
        ]

        return (
            rows["question_primary"]
            .fillna("")
            .tolist()
        )

    def get_dataset(self):

        return self.dataset

    def get_record(self, record_id):

        rows = self.dataset[
            self.dataset["record_id"] == record_id
        ]

        if rows.empty:
            return None

        return rows.iloc[0].to_dict()

    def search_questions(self, keyword):

        keyword = keyword.lower().strip()

        rows = self.dataset[
            self.dataset["question_primary"]
            .str.lower()
            .str.contains(keyword, na=False)
        ]

        return rows.to_dict("records")
    
    def get_related_questions(self, record_id, limit=5):

        current = self.dataset[
            self.dataset["record_id"] == record_id
        ]

        if current.empty:
            return []

        category = current.iloc[0]["category"]

        rows = self.dataset[
            self.dataset["category"] == category
        ]

        rows = rows[
            rows["record_id"] != record_id
        ]

        return (
            rows["question_primary"]
            .head(limit)
            .tolist()
        )

    # ======================================================
    # Ask Question
    # ======================================================

    def ask(self, question):

        processed = preprocess_text(question)

        vector = transform_query(
            self.vectorizer,
            processed
        )

        record, similarity = retrieve_record(
            vector,
            self.tfidf_matrix,
            self.dataset
        )

        if record is None:

            return {
                "success": False,
                "message": "No relevant answer was found."
            }

        return {
            "success": True,
            "record_id": record["record_id"],
            "category": record["category"],
            "question": record["question_primary"],
            "answer": record["answer"],
            "similarity": similarity
        }