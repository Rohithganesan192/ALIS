"""
TF-IDF Vectorization Module for ALIS.

Purpose:
--------
This module converts textual questions into numerical vectors
using the TF-IDF (Term Frequency - Inverse Document Frequency)
algorithm.

The generated vectors are later compared using Cosine Similarity
inside the retrieval engine to identify the most relevant answer.

This module DOES NOT:
---------------------
• Load the dataset.
• Preprocess text.
• Retrieve answers.

Its only responsibility is vectorization.
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

from sklearn.feature_extraction.text import TfidfVectorizer

# TfidfVectorizer converts text into numerical vectors.
#
# TF (Term Frequency)
# -------------------
# Measures how frequently a word appears in a document.
#
# IDF (Inverse Document Frequency)
# --------------------------------
# Reduces the importance of very common words that appear
# in almost every document.
#
# The final TF-IDF score highlights words that are important
# within a document while reducing the influence of common words.


# ==========================================================
# CREATE TF-IDF VECTORIZER
# ==========================================================

def create_vectorizer() -> TfidfVectorizer:
    """
    Create and configure a TF-IDF Vectorizer.

    Returns
    -------
    TfidfVectorizer
        Configured vectorizer object.
    """

    # ------------------------------------------------------
    # lowercase=True
    #
    # Converts every word into lowercase before vectorization.
    #
    # Even though preprocessing.py already converts everything
    # into lowercase, keeping this option provides an extra
    # safety layer.
    # ------------------------------------------------------

    # ------------------------------------------------------
    # stop_words=None
    #
    # We intentionally do NOT remove stopwords here.
    #
    # Stopword removal belongs to preprocessing.py.
    #
    # Keeping it as None avoids duplicate preprocessing.
    # ------------------------------------------------------

    # ------------------------------------------------------
    # token_pattern
    #
    # Default token_pattern ignores some numeric tokens.
    #
    # Since ALIS contains important identifiers like
    #
    # Trim Line 1
    # Chassis Line 2
    # OK01
    # ASM-025
    #
    # we allow every alphanumeric token.
    # ------------------------------------------------------

    # ------------------------------------------------------
    # ngram_range=(1,2)
    #
    # Learn:
    #
    # Single words
    #
    # trim
    # dashboard
    # wheel
    #
    # AND
    #
    # Two-word phrases
    #
    # trim line
    # wheel alignment
    # final inspection
    #
    # This improves retrieval accuracy considerably.
    # ------------------------------------------------------

    vectorizer = TfidfVectorizer(

        lowercase=True,

        stop_words=None,

        token_pattern=r"(?u)\b\w+\b",

        ngram_range=(1, 2)

    )

    return vectorizer


# ==========================================================
# FIT TF-IDF VECTORIZER
# ==========================================================

def fit_vectorizer(
        vectorizer: TfidfVectorizer,
        questions: list[str]
) :
    """
    Learn vocabulary from dataset questions and create
    the TF-IDF matrix.

    Parameters
    ----------
    vectorizer : TfidfVectorizer

        Configured TF-IDF Vectorizer.

    questions : list[str]

        List containing all processed questions
        from the dataset.

    Returns
    -------
    scipy.sparse matrix

        TF-IDF matrix representing the entire dataset.
    """

    # Check whether the questions collection is empty.
    #
    # When questions is a Pandas Series,
    # using "if not questions" raises:
    #
    # ValueError:
    # The truth value of a Series is ambiguous.
    #
    # Therefore we explicitly check its length.

    if questions is None or len(questions) == 0:
        raise ValueError("Questions collection is empty.")

    # ------------------------------------------------------
    # fit_transform()
    #
    # Performs TWO operations.
    #
    # STEP 1
    #
    # Learn every unique word present in the dataset.
    #
    # This becomes the vocabulary.
    #
    # STEP 2
    #
    # Convert every question into a TF-IDF vector.
    #
    # The resulting matrix has:
    #
    # Rows    → Questions
    #
    # Columns → Vocabulary
    # ------------------------------------------------------

    tfidf_matrix = vectorizer.fit_transform(questions)

    return tfidf_matrix


# ==========================================================
# TRANSFORM USER QUERY
# ==========================================================

def transform_query(
        vectorizer: TfidfVectorizer,
        query: str
):
    """
    Convert a processed user query into
    TF-IDF vector format.

    Parameters
    ----------
    vectorizer : TfidfVectorizer

        Already trained vectorizer.

    query : str

        Processed user query.

    Returns
    -------
    scipy.sparse matrix

        Numerical representation of the user query.
    """

    # ------------------------------------------------------
    # Validate query.
    # ------------------------------------------------------

    if not query:

        raise ValueError(
            "Query cannot be empty."
        )

    # ------------------------------------------------------
    # transform()
    #
    # IMPORTANT
    #
    # transform() DOES NOT learn anything.
    #
    # It simply converts the user's query into
    # numerical format using the vocabulary
    # already learned from the dataset.
    #
    # Never call fit() here.
    #
    # Doing so would create a different vocabulary
    # and make similarity comparison impossible.
    # ------------------------------------------------------

    query_vector = vectorizer.transform([query])

    return query_vector


# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    print("\n========== TF-IDF VECTORIZER TEST ==========\n")

    sample_questions = [

        "what is ppe",

        "trim line 2 dashboard installation",

        "wheel alignment procedure",

        "ok 01 inspection",

        "how to install dashboard"

    ]

    vectorizer = create_vectorizer()

    tfidf_matrix = fit_vectorizer(

        vectorizer,

        sample_questions

    )

    print("Vectorizer created successfully.\n")

    print(f"Number of Questions : {len(sample_questions)}")

    print(f"Vocabulary Size     : {len(vectorizer.vocabulary_)}")

    print(f"TF-IDF Matrix Shape : {tfidf_matrix.shape}")

    print("\nVocabulary:\n")

    print(vectorizer.get_feature_names_out())