# ==========================================================
# TEXT PREPROCESSING MODULE FOR ALIS
# ==========================================================

# Purpose:
# --------
# This module prepares user queries before they are passed
# to the TF-IDF vectorizer.

# A user may type the same question in many different ways.

# Example:

# "What is PPE?"
# "what is ppe"
# "WHAT IS PPE???"

# All of these should become the same processed text.

# This preprocessing improves retrieval accuracy.

# ==========================================================


# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

import re

# "re" stands for Regular Expressions.

# It helps us search, replace and manipulate text.

# Example:

# "Hello     World"

# can become

# "Hello World"

import string

# The string module contains predefined collections.

# Example:

# string.punctuation

# returns

# !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

# We use it to remove punctuation marks.

import nltk

# NLTK

# Natural Language Toolkit

# It is one of the most popular NLP libraries in Python.

# We use it for:

# • Tokenization
# • Stopword Removal
# • Lemmatization

from nltk.corpus import stopwords

# stopwords

# Common English words that usually do not carry much meaning.

# Examples:

# is
# the
# are
# an
# of
# to

from nltk.stem import WordNetLemmatizer

# Lemmatizer

# Converts different word forms into their base form.

# Examples:

# workers → worker

# cars → car

# assembling → assemble

from nltk.tokenize import word_tokenize

# Tokenizer

# Splits a sentence into individual words.

# Example:

# "Trim Line 2"

# becomes

# ["trim", "line", "2"]


# ==========================================================
# DOWNLOAD REQUIRED NLTK DATA
# ==========================================================

# These downloads happen only once.
# If the files already exist on your computer,
# NLTK simply skips downloading them.

nltk.download("punkt")

# punkt

# Required for word_tokenize()

nltk.download("stopwords")

# stopwords

# English stopword collection

nltk.download("wordnet")

# wordnet

# Required for lemmatization

nltk.download("omw-1.4")

# Additional WordNet database.


# ==========================================================
# CREATE NLP OBJECTS
# ==========================================================

# Create ONE stopword set.

# Instead of recreating it every time preprocess_text()
# is called, we create it once here.

# This improves performance.

stop_words = set(stopwords.words("english"))

# Create ONE lemmatizer object.

# Again, this is created once and reused.

lemmatizer = WordNetLemmatizer()


# ==========================================================
# TEXT PREPROCESSING FUNCTION
# ==========================================================

def preprocess_text(text: str) -> str:

    """
    Preprocess user input.

    Parameters
    ----------
    text : str
        Raw user query entered through the chatbot.

    Returns
    -------
    str
        Cleaned and normalized query.
    """

    # ------------------------------------------------------
    # STEP 1
    # Handle invalid input.
    # Example:
    
    # None
    
    # or
    
    # ""
    
    # Return an empty string.
    # ------------------------------------------------------

    if not text:
        return ""



    # ------------------------------------------------------
    # STEP 2
    
    # Convert every letter into lowercase.
    
    # Example:
    
    # "Trim Line"
    
    # becomes
    
    # "trim line"
    
    # This prevents case-sensitive matching.
    # ------------------------------------------------------

    text = text.lower()



    # ------------------------------------------------------
    # STEP 3
    
    # Replace hyphen (-) with a space.
    
    # Example:
    
    # OK-01
    
    # becomes
    
    # OK 01
    
    # This allows users to type:
    
    # OK01
    # OK-01
    # OK 01
    
    # with better matching.
    # ------------------------------------------------------

    text = text.replace("-", " ")



    # ------------------------------------------------------
    # STEP 4
    
    # Remove punctuation.
    
    # IMPORTANT
    
    # We DO NOT remove numbers.
    
    # Why?
    
    # Because numbers are meaningful
    # in the ALIS dataset.
    
    # Example:
    
    # Trim Line 1
    
    # is different from
    
    # Trim Line 2
    
    # Removing numbers would reduce
    # retrieval accuracy.
    # ------------------------------------------------------

    punctuation = string.punctuation.replace("-", "")

    text = text.translate(
        str.maketrans("", "", punctuation)
    )



    # ------------------------------------------------------
    # STEP 5
    
    # Remove unnecessary spaces.
    
    # Example:
    
    # "trim      line      2"
    
    # becomes
    
    # "trim line 2"
    # ------------------------------------------------------

    text = re.sub(r"\s+", " ", text)

    text = text.strip()



    # ------------------------------------------------------
    # STEP 6
    
    # Split the sentence into words.
    
    # Example:
    
    # "trim line 2"
    
    # becomes
    
    # ["trim", "line", "2"]
    # ------------------------------------------------------

    tokens = word_tokenize(text)



    # ------------------------------------------------------
    # STEP 7
    
    # Remove stopwords.
    
    # Example:
    
    # "what is the purpose of ppe"
    
    # becomes
    
    # "purpose ppe"
    # ------------------------------------------------------

    cleaned_tokens = []

    for token in tokens:

        if token not in stop_words:

            # ----------------------------------------------
            # STEP 8
            
            # Lemmatization
            
            # Convert words to their dictionary form.
            
            # Examples:
            
            # workers → worker
            
            # cars → car
            
            # assembling → assemble
            # ----------------------------------------------

            token = lemmatizer.lemmatize(token)

            cleaned_tokens.append(token)



    # ------------------------------------------------------
    # STEP 9
    
    # Join all cleaned words back into
    # a complete sentence.
    
    # Example:
    
    # ["trim","line","2"]
    
    # becomes
    
    # "trim line 2"
    # ------------------------------------------------------

    processed_text = " ".join(cleaned_tokens)



    # ------------------------------------------------------
    # STEP 10
    
    # Return the final processed query.
    # ------------------------------------------------------

    return processed_text



# ==========================================================
# MODULE TESTING
# ==========================================================

if __name__ == "__main__":

    # Test queries

    test_queries = [

        "   What     IS      PPE???   ",

        "How do I install Dashboard in Trim Line 2?",

        "Explain OK-01 inspection process.",

        "What happens in Chassis Line 1?",

        "Where is ASM-025 located?"
    ]

    print("\n========== PREPROCESSING TEST ==========\n")

    for query in test_queries:

        print(f"Original Query  : {query}")

        print(f"Processed Query : {preprocess_text(query)}")

        print("-" * 60)