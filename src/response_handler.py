"""
Response Handler for ALIS.

Purpose
-------
This module formats the final chatbot response before it is
displayed to the user.

Responsibilities
----------------
• Display the retrieved answer.
• Display the record ID.
• Display the category.
• Display the similarity score.
• Display a friendly message when no answer is found.

This module DOES NOT:

• Search the dataset.
• Perform TF-IDF vectorization.
• Calculate cosine similarity.
• Load the dataset.

Its only responsibility is formatting the chatbot output.
"""

# ==========================================================
# GENERATE CHATBOT RESPONSE
# ==========================================================

def generate_response(
        record,
        similarity_score: float
) -> str:
    """
    Generate a formatted chatbot response.

    Parameters
    ----------
    record

        Matching dataset record returned
        by the retrieval engine.

        None if no suitable match exists.

    similarity_score : float

        Highest cosine similarity score.

    Returns
    -------
    str

        Formatted response ready to be
        displayed to the user.
    """

    # ------------------------------------------------------
    # STEP 1
    #
    # Check whether a matching record
    # was found.
    #
    # If no record exists, display
    # a friendly message instead.
    # ------------------------------------------------------

    if record is None:

        return (

            "\n============================================================\n"
            "          Assembly Line Information System (ALIS)\n"
            "============================================================\n\n"
            "No relevant answer was found.\n\n"
            "Suggestions:\n"
            "- Try asking the question differently.\n"
            "- Use simpler keywords.\n"
            "- Check for spelling mistakes.\n"
            "- Ask about assembly procedures, safety, equipment or roles.\n\n"
            "============================================================"

        )



    # ------------------------------------------------------
    # STEP 2
    #
    # Extract the required information
    # from the matching dataset record.
    #
    # The record returned by retrieval.py
    # is a single row from the DataFrame.
    # ------------------------------------------------------

    record_id = record["record_id"]

    category = record["category"]

    answer = record["answer"]



    # ------------------------------------------------------
    # STEP 3
    #
    # Create the formatted chatbot response.
    #
    # The response includes:
    #
    # • Record ID
    # • Category
    # • Answer
    # • Similarity Score
    #
    # f-strings are used to insert
    # variable values into the text.
    # ------------------------------------------------------

    response = (

        "\n============================================================\n"
        "          Assembly Line Information System (ALIS)\n"
        "============================================================\n\n"

        f"Record ID        : {record_id}\n"

        f"Category         : {category}\n\n"

        "Answer\n"
        "------------------------------------------------------------\n"

        f"{answer}\n"

        "------------------------------------------------------------\n\n"

        f"Similarity Score : {similarity_score:.2f}\n"

        "============================================================"

    )



    # ------------------------------------------------------
    # STEP 4
    #
    # Return the formatted response.
    #
    # The caller (main.py) will simply
    # print this string.
    # ------------------------------------------------------

    return response


# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    print("\n========== RESPONSE HANDLER TEST ==========\n")

    # ------------------------------------------------------
    # Sample matching record.
    # ------------------------------------------------------

    sample_record = {

        "record_id": "ASM-001",

        "category": "Assembly Shop Overview",

        "answer": "PPE stands for Personal Protective Equipment."
    }

    print("Test Case 1 : Matching Record\n")

    print(

        generate_response(

            sample_record,

            0.92

        )

    )



    print("\n\n")



    print("Test Case 2 : No Matching Record\n")

    print(

        generate_response(

            None,

            0.21

        )

    )