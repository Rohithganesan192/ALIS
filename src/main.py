"""
Main Application for ALIS.

Purpose
-------
This module integrates all components of the Assembly Line
Information System (ALIS) chatbot.

Execution Flow
--------------
1. Load the dataset.
2. Prepare searchable questions.
3. Preprocess dataset questions.
4. Create the TF-IDF vectorizer.
5. Generate the TF-IDF matrix.
6. Accept user queries.
7. Preprocess the query.
8. Convert the query into a TF-IDF vector.
9. Retrieve the best matching record.
10. Generate the chatbot response.
11. Display the response.

This is the entry point of the ALIS application.
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

import sys

# Used to terminate the program safely when a fatal
# error occurs during startup.

from dataset_loader import load_dataset

from preprocessing import preprocess_text

from vectorizer import (
    create_vectorizer,
    fit_vectorizer,
    transform_query
)

from retrieval import retrieve_record

from response_handler import generate_response

from cli_interface import (
    get_user_query,
    display_response
)


# ==========================================================
# MAIN APPLICATION
# ==========================================================

def main():
    """
    Main execution function of ALIS.
    """

    # ------------------------------------------------------
    # STEP 1
    #
    # Load the dataset.
    # ------------------------------------------------------

    try:

        dataset = load_dataset()

    except FileNotFoundError as error:

        print("\nError:")
        print(error)

        sys.exit()

    except ValueError as error:

        print("\nError:")
        print(error)

        print("\nPlease populate:")
        print("data/assembly_shop_dataset.csv")

        sys.exit()


    # ------------------------------------------------------
    # STEP 2
    #
    # Combine searchable text fields.
    #
    # We combine:
    #
    # • Primary Question
    # • Alternative Question
    # • Terminology
    #
    # This improves retrieval accuracy.
    # ------------------------------------------------------

    questions = (

        dataset["question_primary"].fillna("")

        + " "

        + dataset["question_alt"].fillna("")

        + " "

        + dataset["terminology_note"].fillna("")

    )


    # ------------------------------------------------------
    # STEP 3
    #
    # Preprocess every dataset question.
    #
    # This ensures both dataset questions
    # and user queries follow the same
    # preprocessing pipeline.
    # ------------------------------------------------------

    questions = questions.apply(preprocess_text)


    # ------------------------------------------------------
    # STEP 4
    #
    # Create the TF-IDF vectorizer.
    # ------------------------------------------------------

    vectorizer = create_vectorizer()


    # ------------------------------------------------------
    # STEP 5
    #
    # Generate the TF-IDF matrix.
    #
    # Each row represents one dataset record.
    # ------------------------------------------------------

    tfidf_matrix = fit_vectorizer(

        vectorizer,

        questions

    )


    # ------------------------------------------------------
    # STEP 6
    #
    # Display chatbot welcome message.
    # ------------------------------------------------------

    print("\n============================================================")
    print("          Assembly Line Information System (ALIS)")
    print("============================================================")

    print("\nType 'exit' to close the chatbot.\n")


    # ------------------------------------------------------
    # STEP 7
    #
    # Main chatbot loop.
    # ------------------------------------------------------

    while True:


        # --------------------------------------------------
        # Read user query.
        # --------------------------------------------------

        user_query = get_user_query()


        # --------------------------------------------------
        # Exit condition.
        # --------------------------------------------------

        if user_query.lower() == "exit":

            print("\nThank you for using ALIS.")

            break


        # --------------------------------------------------
        # Preprocess user query.
        # --------------------------------------------------

        processed_query = preprocess_text(

            user_query

        )


        # --------------------------------------------------
        # Convert query into TF-IDF vector.
        # --------------------------------------------------

        query_vector = transform_query(

            vectorizer,

            processed_query

        )


        # --------------------------------------------------
        # Retrieve the best matching record.
        # --------------------------------------------------

        record, score = retrieve_record(

            query_vector,

            tfidf_matrix,

            dataset

        )


        # --------------------------------------------------
        # Display debugging information.
        #
        # These print statements are useful
        # during development and testing.
        # --------------------------------------------------

        if record is not None:

            print("\nMatched Question:")

            print(record["question_primary"])

            print("\nSimilarity Score:")

            print(f"{score:.4f}")

        else:

            print("\nNo matching record found.")

            print(f"Highest Similarity Score: {score:.4f}")


        # --------------------------------------------------
        # Generate formatted chatbot response.
        # --------------------------------------------------

        response = generate_response(

            record,

            score

        )


        # --------------------------------------------------
        # Display the response.
        # --------------------------------------------------

        display_response(

            response

        )


# ==========================================================
# PROGRAM ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n\nProgram terminated by the user.")

    except Exception as e:
        import traceback

        print("\nAn unexpected error occurred.\n")

        traceback.print_exc()

        print(e)