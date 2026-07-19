# Fruit Quality Grader (v3)

## Student Information

**Name:** Sidra Khan  
**Registration No.:** Mtech-AI26066  

---

## Project Overview

Fruit Quality Grader (v3) is a machine learning based GUI application that automatically classifies fruit quality. The system uses measurable fruit features such as weight, diameter, color score, sweetness, and firmness to predict quality categories.

The purpose of this project is to reduce manual fruit grading errors and provide faster and more consistent quality assessment.

---

## Problem Statement

Traditional fruit grading is performed manually, which can be time-consuming and inconsistent. This project provides an automated solution using machine learning classification.

---

## Technologies Used

- Python
- Tkinter (GUI Development)
- Scikit-learn (Machine Learning)
- Pandas (Data Processing)
- Joblib (Model Saving)

---

## Algorithm Used

**Decision Tree Classifier**

The Decision Tree algorithm is used to classify fruits into different quality categories:

- Excellent
- Good
- Average
- Poor

---

## Dataset Description

The dataset contains fruit features:

- Weight
- Diameter
- Color Score
- Sweetness
- Firmness
- Ripeness
- Quality

The model learns patterns from these features and predicts the quality of new fruit samples.

---

## Project Structure
```
Fruit_Quality_Grader/

│── dataset.csv
│── train_model.py
│── model.pkl
│── gui.py
│── requirements.txt
│── README.md
│── Fruit.png
│── Generate dataset.py
│── Prediction_history.csv
```

---

## Installation

Install the required libraries using:

```
py -m pip install -r requirements.txt
```

---
---

## How to Run


### Step 1: Train the Model

Run:

py train_model.py

This will train the Decision Tree model and create the `model.pkl` file.

---

### Step 2: Run the Application

Run:

```
py gui.py
```

The Tkinter GUI application will open and allow the user to enter fruit details and predict quality.

---

## Features

- User-friendly Tkinter interface
- Fruit feature input system
- Ripeness selection
- Decision Tree-based prediction
- Fruit quality classification
- Prediction history saving
- Error handling for invalid inputs

---

## Output

The application predicts fruit quality into the following categories:

- Excellent
- Good
- Average
- Poor

---

## Conclusion

Fruit Quality Grader (v3) demonstrates how machine learning can be used to automate fruit quality classification. The Decision Tree Classifier provides a simple and effective approach for beginner-level AI applications by making predictions based on measurable fruit characteristics.
