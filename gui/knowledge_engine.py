"""
=========================================================
ALIS Knowledge Engine
=========================================================

Purpose
-------
Builds an intelligent index from the ALIS dataset.

Responsibilities
----------------
1. Load dataset
2. Build category index
3. Build terminology index
4. Build keyword index
5. Provide question suggestions
6. Provide related questions
7. Build AI context
"""

from pathlib import Path
from collections import defaultdict
import pandas as pd
import re


class KnowledgeEngine:

    def __init__(self, dataset_path=None):

        if dataset_path is None:

            project_root = Path(__file__).resolve().parent.parent

            data_folder = project_root / "data"

            csv_files = list(data_folder.glob("*.csv"))

            if not csv_files:
                raise FileNotFoundError(
                    "No CSV dataset found inside data folder."
                )

            dataset_path = csv_files[0]

        self.dataset = pd.read_csv(dataset_path).fillna("")

        self.category_index = defaultdict(list)

        self.terminology_index = defaultdict(list)

        self.keyword_index = defaultdict(set)

        self.related_questions = defaultdict(list)

        self.question_suggestions = []

        self.category_counts = {}

        self.build_indexes()

    # ======================================================
    # TEXT TOKENIZER
    # ======================================================

    def tokenize(self, text):

        return re.findall(
            r"[a-zA-Z0-9]+",
            str(text).lower()
        )

    # ======================================================
    # BUILD ALL INDEXES
    # ======================================================

    def build_indexes(self):

        for _, row in self.dataset.iterrows():

            record = row.to_dict()

            category = record["category"]

            question = record["question_primary"]

            answer = record["answer"]

            terminology = record["terminology_note"]

            alt_question = record["question_alt"]

            self.category_index[category].append(record)

            self.question_suggestions.append(question)

            combined_text = " ".join([
                question,
                alt_question,
                terminology,
                category
            ])

            for token in self.tokenize(combined_text):

                if len(token) > 2:

                    self.keyword_index[token].add(
                        record["record_id"]
                    )

            if terminology.strip():

                terms = re.split(
                    r"[,;/]",
                    terminology
                )

                for term in terms:

                    term = term.strip()

                    if term:

                        self.terminology_index[
                            term.lower()
                        ].append(record)

        self.build_category_counts()

        self.build_related_questions()

    # ======================================================
    # CATEGORY COUNTS
    # ======================================================

    def build_category_counts(self):

        self.category_counts.clear()

        for category in self.category_index:

            self.category_counts[category] = len(
                self.category_index[category]
            )

    # ======================================================
    # RELATED QUESTIONS
    # ======================================================

    def build_related_questions(self):

        grouped = self.dataset.groupby("category")

        for _, group in grouped:

            questions = list(
                group["question_primary"]
            )

            for question in questions:

                related = []

                for q in questions:

                    if q != question:

                        related.append(q)

                self.related_questions[question] = related[:5]

    # ======================================================
    # PUBLIC METHODS
    # ======================================================

    def get_categories(self):

        return sorted(
            self.category_index.keys()
        )

    def get_category_count(self, category):

        return self.category_counts.get(
            category,
            0
        )

    def get_questions_by_category(
        self,
        category
    ):

        records = self.category_index.get(
            category,
            []
        )

        return [
            record["question_primary"]
            for record in records
        ]

    def get_question_suggestions(
        self,
        limit=10
    ):

        return self.question_suggestions[:limit]
    
    def get_related_questions(
        self,
        question,
        limit=5
    ):

        return self.related_questions.get(
            question,
            []
        )[:limit]

    def search_by_keyword(
        self,
        keyword
    ):

        keyword = keyword.lower().strip()

        if keyword not in self.keyword_index:
            return []

        ids = self.keyword_index[keyword]

        results = self.dataset[
            self.dataset["record_id"].isin(ids)
        ]

        return results.to_dict("records")

    def search_terminology(
        self,
        term
    ):

        return self.terminology_index.get(
            term.lower().strip(),
            []
        )

    def build_context(
        self,
        record_ids,
        max_records=5
    ):

        context = []

        filtered = self.dataset[
            self.dataset["record_id"].isin(record_ids)
        ].head(max_records)

        for _, row in filtered.iterrows():

            context.append({
                "record_id": row["record_id"],
                "category": row["category"],
                "question": row["question_primary"],
                "answer": row["answer"]
            })

        return context

    def get_statistics(self):

        return {

            "total_records": len(self.dataset),

            "total_categories": len(
                self.category_index
            ),

            "total_keywords": len(
                self.keyword_index
            ),

            "total_terms": len(
                self.terminology_index
            )
        }

    def refresh(self):

        self.category_index.clear()

        self.keyword_index.clear()

        self.terminology_index.clear()

        self.related_questions.clear()

        self.question_suggestions.clear()

        self.category_counts.clear()

        self.build_indexes()


if __name__ == "__main__":

    engine = KnowledgeEngine()

    print("=" * 50)
    print("ALIS Knowledge Engine")
    print("=" * 50)

    stats = engine.get_statistics()

    print(f"Records      : {stats['total_records']}")
    print(f"Categories   : {stats['total_categories']}")
    print(f"Keywords     : {stats['total_keywords']}")
    print(f"Terminologies: {stats['total_terms']}")

    print("\nCategories:\n")

    for category in engine.get_categories():

        print(
            f"- {category} "
            f"({engine.get_category_count(category)})"
        )