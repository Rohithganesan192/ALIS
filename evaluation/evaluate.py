# Load the dataset.
# Load test_queries.csv.
# Build the TF-IDF model.
# Run every test query automatically.
# Compare the predicted record with expected_record_id.
# Save the results.
# Print a performance summary.

"""
ALIS Evaluation Program.

Purpose
-------
This program evaluates the retrieval performance of the
Assembly Line Information System (ALIS).

Workflow
--------
1. Load the knowledge base.
2. Load test queries.
3. Preprocess dataset questions.
4. Train TF-IDF vectorizer.
5. Evaluate every test query.
6. Compare predicted and expected record IDs.
7. Generate evaluation report.
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

import sys
import time
from pathlib import Path

import pandas as pd

# Allow imports from src/
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT / "src"))

from config import TEST_QUERY_FILE
from dataset_loader import load_dataset
from preprocessing import preprocess_text
from retrieval import retrieve_record
from vectorizer import (
    create_vectorizer,
    fit_vectorizer,
    transform_query
)

from evaluation_utils import (
    calculate_accuracy,
    calculate_average_similarity,
    save_results_csv,
    save_summary_report,
    print_summary
)

# ==========================================================
# OUTPUT FILES
# ==========================================================

RESULT_FILE = PROJECT_ROOT / "evaluation" / "evaluation_results.csv"

SUMMARY_FILE = PROJECT_ROOT / "evaluation" / "evaluation_summary.txt"

# ==========================================================
# MAIN
# ==========================================================

def main():

    print("\nLoading dataset...")

    dataset = load_dataset()

    print("Loading test queries...")

    test_queries = pd.read_csv(TEST_QUERY_FILE)

    print("Preparing knowledge base...")

    questions = (
        dataset["question_primary"].fillna("")
        + " "
        + dataset["question_alt"].fillna("")
        + " "
        + dataset["terminology_note"].fillna("")
    )

    questions = questions.apply(preprocess_text)

    vectorizer = create_vectorizer()

    tfidf_matrix = fit_vectorizer(

        vectorizer,

        questions

    )

    results = []

    similarity_scores = []

    response_times = []

    correct_predictions = 0
    high_confidence = 0
    medium_confidence = 0
    low_confidence = 0

    category_results = {}

    print("\nRunning Evaluation...\n")

    for _, row in test_queries.iterrows():

        query = row["query"]

        expected_record = row["expected_record_id"]

        expected_category = row["expected_category"]

        processed_query = preprocess_text(query)

        query_vector = transform_query(

            vectorizer,

            processed_query

        )
        start_time = time.perf_counter()
        record, similarity = retrieve_record(

            query_vector,

            tfidf_matrix,

            dataset

        )
        response_time = (time.perf_counter() - start_time) * 1000

        response_times.append(response_time)

        similarity_scores.append(similarity)

        if similarity >= 0.85:

            confidence = "High"

        elif similarity >= 0.65:

            confidence = "Medium"

        else:

            confidence = "Low"

        if record is None:

            predicted_record = None

            status = "Incorrect"

        else:

            predicted_record = record["record_id"]

            if predicted_record == expected_record:

                status = "Correct"

                correct_predictions += 1

            else:

                status = "Incorrect"

        results.append({

            "test_id": row["test_id"],

            "query": query,

            "expected_record_id": expected_record,

            "predicted_record_id": predicted_record,

            "similarity_score": round(similarity, 4),

            "response_time_ms": round(response_time, 2),

            "confidence": confidence,
            
            "status": status

        })

    total_queries = len(results)

    incorrect_predictions = total_queries - correct_predictions

    accuracy = calculate_accuracy(

        correct_predictions,

        total_queries

    )

    average_similarity = calculate_average_similarity(

        similarity_scores

    )

    average_response_time = sum(response_times) / len(response_times)

    fastest_response = min(response_times)

    slowest_response = max(response_times)

    summary = {

        "Total Queries": total_queries,

        "Correct Predictions": correct_predictions,

        "Incorrect Predictions": incorrect_predictions,

        "Accuracy (%)": round(accuracy, 2),

        "Average Similarity": round(average_similarity, 4),

        "Average Response Time (ms)": round(average_response_time, 2),

        "Fastest Response (ms)": round(fastest_response, 2),

        "Slowest Response (ms)": round(slowest_response, 2)

    }

    save_results_csv(

        results,

        RESULT_FILE

    )

    save_summary_report(

        summary,

        SUMMARY_FILE

    )

    print_summary(summary)

    print("\nEvaluation completed successfully.")

    print(f"\nResults File : {RESULT_FILE}")

    print(f"Summary File : {SUMMARY_FILE}")


# ==========================================================
# PROGRAM ENTRY
# ==========================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nEvaluation cancelled by user.")

    except Exception as error:

        import traceback

        traceback.print_exc()