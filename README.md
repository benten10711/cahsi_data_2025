# CAHSI Data Analytics Challenge 2025

This repository contains the Python solution submitted for the CAHSI Data Analytics Challenge at the 2025 GMiS Conference in San Diego.

## Project Overview

The goal of this challenge was to predict solar panel DC output values based on a set of weather features provided in two CSV files. Our team developed a linear regression model in Python using pandas and scikit-learn.

## Approach

- Preprocessed the dataset using pandas
- Standardized input features with `StandardScaler`
- Applied a `LinearRegression` model to predict the target (DC output)
- Generated predictions for test data and saved results in the required format (`answer.txt`)

## Usage

1. Place `D1.csv` (training data, with DC values) and `D2.csv` (test data, no DC values) in the project directory.
2. Run the Python script:
    ```
    python testing.py
    ```
3. The script will create an `answer.txt` file containing the predicted DC values for all rows in `D2.csv`, formatted for competition submission.

## Team

- Benjamin Muniz
- Kevin Vilchis
- Carlos Gonzalez

Special thanks to Professor Efren Lopez (NMSU) for his guidance and support. Huge thanks to CAHSI, GMiS, and UTEP Computer Science department for this opportunity.
