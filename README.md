# Task 5: Python Basics – Reading Data + Simple Cleaning (Pandas)

This project demonstrates essential data cleaning techniques using the Python `pandas` library, applied to the famous **Titanic Dataset**.

## Project Overview
The goal of this task was to replace manual Excel cleaning with a reproducible Python script. The script performs the following operations:
1.  **Loading Data:** Reads the `titanic.csv` file into a Pandas DataFrame.
2.  **Exploration:** Uses `.head()` and `.info()` to understand the dataset structure.
3.  **Missing Value Identification:** Detects null values using `.isnull().sum()`.
4.  **Data Cleaning:**
    -   Fills missing `Age` values with the **median**.
    -   Drops the `Cabin` column due to excessive missing data (over 75%).
    -   Fills missing `Embarked` values with the **mode**.
5.  **Duplicate Removal:** Checks for and removes duplicate rows using `.drop_duplicates()`.
6.  **Data Transformation:**
    -   Converts `Survived` to an integer type.
    -   Creates new features: `FamilySize` (SibSp + Parch + 1) and `IsAlone`.
7.  **Export:** Saves the cleaned data to `cleaned_data.csv`.

## Files Included
-   `task5_cleaning.py`: The main Python script for data cleaning.
-   `titanic.csv`: The raw input dataset.
-   `cleaned_data.csv`: The final cleaned dataset.

## How to Run
Ensure you have `pandas` and `numpy` installed:
```bash
pip install pandas numpy
```
Run the script:
```bash
python3 task5_cleaning.py
```
