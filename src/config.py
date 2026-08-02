"""
Configuration Settings for ALIS.

Purpose
-------
This module acts as the single source of truth for all
configurable values used throughout the application.

Keeping configuration values in one place makes the
application easier to maintain and modify.

Examples:
---------
• File paths
• NLP parameters
• Similarity threshold
• Language settings
"""

# ==========================================================
# IMPORT REQUIRED LIBRARIES
# ==========================================================

from pathlib import Path
import sys

# Path
#
# pathlib.Path provides an object-oriented way of working
# with files and directories.
#
# It automatically handles differences between
# Windows, Linux and macOS file systems.


# ==========================================================
# PROJECT PATHS
# ==========================================================

# ----------------------------------------------------------
# PROJECT ROOT
#
# __file__
#
# Contains the absolute path of this file.
#
# Example:
#
# ALIS/src/config.py
#
# Path(__file__).resolve()
#
# Converts it into an absolute path.
#
# .parent
#
# Moves one folder up.
#
# ALIS/src
#
# .parent.parent
#
# Moves another folder up.
#
# ALIS/
#
# PROJECT_ROOT stores the project's root folder.
# ----------------------------------------------------------

if getattr(sys, "frozen", False):
    PROJECT_ROOT = Path(sys._MEIPASS)
else:
    PROJECT_ROOT = Path(__file__).resolve().parent.parent


# ----------------------------------------------------------
# DATA DIRECTORY
#
# Creates the path:
#
# ALIS/data
# ----------------------------------------------------------

DATA_DIR = PROJECT_ROOT / "data"


# ----------------------------------------------------------
# DATASET FILE
#
# Main knowledge base used by ALIS.
#
# ALIS/data/assembly_shop_dataset.csv
# ----------------------------------------------------------

DATASET_FILE = DATA_DIR / "assembly_shop_dataset.csv"


# ----------------------------------------------------------
# TEST QUERY FILE
#
# Optional dataset used during evaluation.
# ----------------------------------------------------------

TEST_QUERY_FILE = DATA_DIR / "test_queries.csv"


# ----------------------------------------------------------
# CATEGORY REFERENCE FILE
#
# Optional reference file for chatbot categories.
# ----------------------------------------------------------

CATEGORY_FILE = DATA_DIR / "category_reference.csv"


# ==========================================================
# NLP CONFIGURATION
# ==========================================================

# ----------------------------------------------------------
# COSINE SIMILARITY THRESHOLD
#
# Only records having similarity score
# greater than or equal to this value
# will be accepted.
#
# Larger Threshold
#
# Higher Precision
#
# Lower Recall
#
# Smaller Threshold
#
# Higher Recall
#
# Lower Precision
#
# Current Value:
#
# 0.30
# ----------------------------------------------------------

SIMILARITY_THRESHOLD = 0.30


# ----------------------------------------------------------
# LANGUAGE
#
# Default language used during preprocessing.
#
# Future versions may support:
#
# english
# tamil
# hindi
# etc.
# ----------------------------------------------------------

LANGUAGE = "english"

# ==========================================================
# EVALUATION FILES
# ==========================================================

EVALUATION_DIR = PROJECT_ROOT / "evaluation"

TEST_QUERY_FILE = DATA_DIR / "test_queries.csv"

EVALUATION_RESULT_FILE = EVALUATION_DIR / "evaluation_results.csv"

EVALUATION_SUMMARY_FILE = EVALUATION_DIR / "evaluation_summary.txt"