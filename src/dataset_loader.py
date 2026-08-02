"""
Dataset Loader for ALIS.

Purpose:
--------
This module is responsible for loading the assembly shop dataset
from the CSV file into a Pandas DataFrame. It also performs
basic validation before making the dataset available to the
rest of the application.
"""

import pandas as pd

from src.config import DATASET_FILE


# Required columns for the ALIS dataset.
# Every dataset must contain these columns.

REQUIRED_COLUMNS = [
    "record_id",
    "category",
    "question_primary",
    "answer",
    "source_note",
    "question_alt",
    "terminology_note",
    "confidence_note"
]


def load_dataset() -> pd.DataFrame:
    """
    Loads the assembly shop dataset.

    Returns:
        pandas.DataFrame:
            The validated dataset.

    Raises:
        FileNotFoundError:
            If the dataset CSV file cannot be found.

        ValueError:
            If the dataset is empty.

        ValueError:
            If any required columns are missing.
    """

    try:
        # Read the CSV file into a Pandas DataFrame.
        dataset = pd.read_csv(DATASET_FILE)

    except FileNotFoundError as error:

        # Raise a more descriptive error message.

        raise FileNotFoundError(
            f"Dataset file not found:\n{DATASET_FILE}"
        ) from error

    # Check whether the dataset contains any records.

    if dataset.empty:
        raise ValueError("The assembly shop dataset is empty.")

    # Validate that all required columns exist.

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in dataset.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    # Remove duplicate records, if any.

    dataset.drop_duplicates(inplace=True)

    # Reset the row index after removing duplicates.

    dataset.reset_index(drop=True, inplace=True)

    # Return the validated DataFrame.

    return dataset


# ------------------------------------------------------------------
# This block executes ONLY when this file is run directly.
#
# Example:
#     python dataset_loader.py
#
# It does NOT execute when another module imports load_dataset().
# This allows us to test this module independently.
# ------------------------------------------------------------------

if __name__ == "__main__":

    dataset = load_dataset()

    print("Dataset loaded successfully.\n")

    # Display dataset statistics.

    print(f"Number of records : {len(dataset)}")
    print(f"Number of columns : {len(dataset.columns)}")
    print(f"Dataset shape     : {dataset.shape}\n")

    print("Column Names:")
    print(list(dataset.columns))

    print("\nFirst Five Records:\n")

    print(dataset.head())