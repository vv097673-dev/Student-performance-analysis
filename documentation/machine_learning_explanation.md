# Beginner Guide to the Machine Learning Modules

## Pandas

Pandas stores tables as DataFrames. It reads CSV files, filters rows, calculates summaries, and
handles missing values.

## Streamlit

Streamlit turns Python functions into an interactive web application. Widgets such as sliders,
select boxes, forms, and buttons collect input from the user.

## EDA

Exploratory Data Analysis (EDA) means reviewing and visualizing data before modeling. It helps find
missing values, outliers, distributions, relationships, and duplicate records.

## Correlation

Correlation measures whether two numerical variables tend to change together. Positive values
mean they increase together, negative values mean one tends to decrease as the other increases,
and values near zero indicate little linear relationship. Correlation does not prove causation.

## K-Means

K-Means separates records into K groups:

1. It standardizes numerical values.
2. It creates K initial cluster centers.
3. It assigns each student to the nearest center.
4. It updates centers and repeats until assignments stabilize.

The result is based on selected features and should not be a definitive judgment of a student.

## Random Forest

A Random Forest combines many decision trees. Each tree learns from a bootstrapped sample and
random feature choices. Their predictions are averaged for regression.

## Training and Prediction

The dashboard separates the data into training and testing sets. The training set teaches the
pipeline. The test set provides an unbiased first measure of performance. Preprocessing happens
inside the pipeline, preventing the model from seeing test-only patterns.

The form sends values as one student row. The pipeline applies scaling and one-hot encoding, then
the forest estimates an exam score between 0 and 100.
