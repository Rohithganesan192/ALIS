"""
Command Line Interface (CLI) for ALIS.

Purpose
-------
This module provides a simple terminal-based interface
for interacting with the ALIS chatbot.

Responsibilities
----------------
• Accept user input.
• Validate user input.
• Display chatbot responses.

This module DOES NOT:

• Load the dataset.
• Perform preprocessing.
• Calculate similarity.
• Retrieve answers.

Its only responsibility is handling
communication between the user and ALIS.
"""

# ==========================================================
# GET USER QUERY
# ==========================================================

def get_user_query() -> str:
    """
    Read a question from the user.

    Returns
    -------
    str

        Valid user question.
    """

    while True:

        # --------------------------------------------------
        # Read user input.
        #
        # strip()
        #
        # Removes unnecessary spaces from
        # the beginning and end.
        # --------------------------------------------------

        user_query = input("\nAsk ALIS: ").strip()


        # --------------------------------------------------
        # Check whether the user entered
        # any text.
        # --------------------------------------------------

        if user_query:

            return user_query


        # --------------------------------------------------
        # Empty input.
        #
        # Ask the user again.
        # --------------------------------------------------

        print("\nPlease enter a question.")


# ==========================================================
# DISPLAY RESPONSE
# ==========================================================

def display_response(response: str) -> None:
    """
    Display the chatbot response.

    Parameters
    ----------
    response : str

        Formatted response generated
        by response_handler.py
    """

    print()

    print("=" * 60)

    print(response)

    print("=" * 60)


# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    print("\n========== CLI MODULE TEST ==========\n")

    query = get_user_query()

    print("\nYou entered:")

    print(query)

    print("\nTesting display_response()\n")

    display_response(

        "This is a sample response from ALIS."

    )