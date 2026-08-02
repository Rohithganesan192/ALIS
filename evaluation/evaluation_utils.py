"""
Evaluation Utility Functions for ALIS.

Purpose
-------
This module contains helper functions used during
the evaluation of the Assembly Line Information System (ALIS).

Responsibilities
----------------
• Calculate evaluation metrics
• Save evaluation results to CSV
• Save evaluation summary to a text file
• Display evaluation summary

This module DOES NOT:

• Load the dataset
• Perform preprocessing
• Perform TF-IDF vectorization
• Retrieve answers

Those responsibilities belong to other modules.
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

import pandas as pd


# ==========================================================
# CALCULATE ACCURACY
# ==========================================================

def calculate_accuracy(correct_predictions: int,
                       total_queries: int) -> float:
    """
    Calculate evaluation accuracy.

    Parameters
    ----------
    correct_predictions : int
        Number of correctly predicted records.

    total_queries : int
        Total number of test queries.

    Returns
    -------
    float
        Accuracy percentage.
    """

    if total_queries == 0:
        return 0.0

    return (correct_predictions / total_queries) * 100


# ==========================================================
# CALCULATE AVERAGE SIMILARITY
# ==========================================================

def calculate_average_similarity(similarity_scores: list[float]) -> float:
    """
    Calculate average cosine similarity.

    Parameters
    ----------
    similarity_scores : list[float]

    Returns
    -------
    float
        Average similarity score.
    """

    if len(similarity_scores) == 0:
        return 0.0

    return sum(similarity_scores) / len(similarity_scores)


# ==========================================================
# SAVE RESULTS TO CSV
# ==========================================================

def save_results_csv(results: list[dict],
                     output_file):
    """
    Save evaluation results into a CSV file.

    Parameters
    ----------
    results : list[dict]

        List containing evaluation results.

    output_file

        Destination CSV path.
    """

    dataframe = pd.DataFrame(results)

    dataframe.to_csv(

        output_file,

        index=False

    )


# ==========================================================
# SAVE SUMMARY REPORT
# ==========================================================

def save_summary_report(summary: dict,
                        output_file):
    """
    Save evaluation summary into a text file.

    Parameters
    ----------
    summary : dict

        Dictionary containing evaluation metrics.

    output_file

        Destination text file.
    """

    with open(output_file, "w", encoding="utf-8") as file:

        file.write("ALIS EVALUATION SUMMARY\n")
        file.write("=" * 60)
        file.write("\n\n")

        for key, value in summary.items():

            file.write(f"{key:<30}: {value}\n")


# ==========================================================
# PRINT SUMMARY
# ==========================================================

def print_summary(summary: dict):
    """
    Display evaluation summary.

    Parameters
    ----------
    summary : dict
    """

    print("\n")
    print("=" * 60)
    print("ALIS EVALUATION SUMMARY")
    print("=" * 60)

    for key, value in summary.items():

        print(f"{key:<30}: {value}")

    print("=" * 60)


# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    sample_summary = {

        "Total Queries": 100,
        "Correct Predictions": 96,
        "Incorrect Predictions": 4,
        "Accuracy (%)": 96.00,
        "Average Similarity": 0.89

    }

    print_summary(sample_summary)