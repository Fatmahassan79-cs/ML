# Salary Prediction Project

Project Overview

In this project, I use a dataset called Salary to predict salaries based on different features.

Models Used

I trained and tested four machine learning models:

* Linear Regression
* Decision Tree
* Random Forest
* XGBoost

Model Evaluation

I compared the four models using different evaluation metrics:

* MAE
* MSE
* RMSE
* R² Score

I focused on the R² Score because it shows how much of the variation in salary the model can explain. A higher R² Score means the model explains more of the variation in the data.

Best Model

After comparing all models, Random Forest achieved the best results with an R² Score of 0.94063.

I selected Random Forest because it gave the lowest prediction errors and the highest R² Score among the four models.

Project Goal

The goal is to build a model that can predict salaries accurately and use the best model in a Streamlit application.