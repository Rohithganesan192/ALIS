"""
Retrieval Engine for ALIS.

Purpose
-------
This module compares the user's processed query with every
question stored in the knowledge base.

The comparison is performed using:

1. TF-IDF vectors
2. Cosine Similarity

The record having the highest similarity score is returned,
provided the similarity score is greater than or equal to the
configured threshold.

This module DOES NOT:

• Load the dataset.
• Perform text preprocessing.
• Create TF-IDF vectors.

Its only responsibility is retrieving the best matching record.
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

from sklearn.metrics.pairwise import cosine_similarity

# cosine_similarity()
#
# Measures how similar two vectors are.
#
# Similarity Score Range:
#
# 0.0  → Completely different
#
# 0.5  → Moderately similar
#
# 1.0  → Exactly identical

from src.config import SIMILARITY_THRESHOLD

# The minimum similarity score required
# before the chatbot accepts a retrieved answer.


# ==========================================================
# RETRIEVE BEST MATCHING RECORD
# ==========================================================

def retrieve_record(
        query_vector,
        tfidf_matrix,
        dataset
):
    """
    Retrieve the dataset record that best matches
    the user's processed query.

    Parameters
    ----------
    query_vector

        TF-IDF vector representing
        the user's processed query.

    tfidf_matrix

        TF-IDF matrix representing
        every processed dataset question.

    dataset

        Pandas DataFrame containing
        the complete knowledge base.

    Returns
    -------
    tuple

        (matching_record, similarity_score)

        matching_record

            Matching dataset row.

            None if no suitable record exists.

        similarity_score

            Highest cosine similarity score.
    """

    # ------------------------------------------------------
    # STEP 1
    #
    # Validate the inputs.
    # ------------------------------------------------------

    if query_vector is None:

        raise ValueError(
            "Query vector cannot be None."
        )

    if tfidf_matrix is None:

        raise ValueError(
            "TF-IDF matrix cannot be None."
        )

    if dataset is None or dataset.empty:

        raise ValueError(
            "Dataset cannot be empty."
        )



    # ------------------------------------------------------
    # STEP 2
    #
    # Calculate cosine similarity.
    #
    # The user's query vector is compared with
    # EVERY record inside the dataset.
    #
    # Example:
    #
    # Query
    #
    #      ↓
    #
    # Record 1 → 0.31
    #
    # Record 2 → 0.84
    #
    # Record 3 → 0.52
    #
    # Record 4 → 0.91
    #
    # Record 5 → 0.27
    #
    # ...
    #
    # The result is an array containing one
    # similarity score for every dataset record.
    # ------------------------------------------------------

    similarity_scores = cosine_similarity(

        query_vector,

        tfidf_matrix

    )[0]



    # ------------------------------------------------------
    # STEP 3
    #
    # Identify the highest similarity score.
    #
    # argmax()
    #
    # Returns the index of the largest value.
    # ------------------------------------------------------

    best_match_index = similarity_scores.argmax()



    # ------------------------------------------------------
    # STEP 4
    #
    # Retrieve the similarity score
    # of the best matching record.
    # ------------------------------------------------------

    best_match_score = similarity_scores[best_match_index]



    # ------------------------------------------------------
    # STEP 5
    #
    # Compare against the similarity threshold.
    #
    # Example:
    #
    # Threshold = 0.40
    #
    # Best Score = 0.83
    #
    # Accept
    #
    # --------------------
    #
    # Threshold = 0.40
    #
    # Best Score = 0.18
    #
    # Reject
    # ------------------------------------------------------

    if best_match_score >= SIMILARITY_THRESHOLD:



        # --------------------------------------------------
        # STEP 6
        #
        # Retrieve the matching dataset row.
        #
        # iloc[]
        #
        # Selects a row based on its position.
        # --------------------------------------------------

        matching_record = dataset.iloc[best_match_index]



        # --------------------------------------------------
        # STEP 7
        #
        # Return BOTH:
        #
        # 1. Matching record
        #
        # 2. Similarity score
        # --------------------------------------------------

        return (

            matching_record,

            best_match_score

        )



    # ------------------------------------------------------
    # STEP 8
    #
    # No sufficiently similar record exists.
    #
    # Return:
    #
    # None
    #
    # together with the highest similarity score.
    #
    # This score is useful for debugging.
    # ------------------------------------------------------

    return (

        None,

        best_match_score

    )


# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    print("\n========== RETRIEVAL MODULE ==========\n")

    print("This module cannot be tested independently.")

    print("\nReason:")

    print("- It requires a dataset.")

    print("- It requires a trained TF-IDF vectorizer.")

    print("- It requires a TF-IDF matrix.")

    print("- It requires a processed user query.")

    print("\nThis module will be tested after integration inside main.py.")