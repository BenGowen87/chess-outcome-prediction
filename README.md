# chess-match-outcome-prediction

## Project overview

This project investigates whether the Elo rating difference between two chess players can be used to predict the outcome of a chess game. Using Python, a dataset containing over 20,000 online chess games is analysed to investigate patterns within the data and explore how player ratings influence the probability of winning.

The project then applies Logistic Regression to build a predictive model capable of estimating whether White will win a game based on the rating difference between the players. The model is evaluated using a confusion matrix, classification report, ROC curve and AUC score.

## Key Objectives

- Load and prepare a dataset of online chess games.
- Explore the characteristics of the dataset using visualisations.
- Investigate the relationship between Elo rating difference and game outcome.
- Build a Logistic Regression classification model.
- Evaluate the model using multiple classification metrics.
- Interpret the strengths and limitations of the model.

## Project structure

Notebook 1 - this notebook loads the chess dataset, inspects the variables and prepares the data for analysis. The target variable used for the classification model is also created.

Notebook 2 - this notebook performs exploratory data analysis by investigating player ratings, game outcomes, opening popularity, game length and rating differences. A range of visualisations are produced to identify trends within the dataset.

Notebook 3 - this notebook investigates the relationship between Elo rating difference and the probability of White winning. The distribution of rating differences is analysed and Logistic Regression is introduced to model the relationship between rating difference and match outcome.

Notebook 4 - this notebook builds a Logistic Regression model using the rating difference as the predictor variable. The data is split into training and testing sets before evaluating the model using accuracy, a confusion matrix, classification report, ROC curve and AUC score. The notebook concludes by interpreting the model's performance and discussing its limitations.

## Limitations

- The model only uses Elo rating difference as the predictor variable.
- Chess game outcomes are influenced by many additional factors such as opening choice, tactical mistakes and player decisions.
- The model predicts whether White wins rather than distinguishing between White wins, Black wins and draws separately.

## Extensions

- Include additional features such as opening, game length and time control.
- Compare Logistic Regression with Decision Trees and Random Forests.
- Optimise the model using hyperparameter tuning.
- Develop a multiclass model capable of predicting White wins, Black wins and draws.

## Technologies used

- Python
- pandas
- NumPy
- Matplotlib
- scikit-learn
- Jupyter Notebook

## Key findings

- White's probability of winning increases as the Elo rating difference increases in White's favour.
- Logistic Regression successfully models the relationship between rating difference and the probability of a White win.
- The model achieved approximately **65% test accuracy**, demonstrating that Elo rating difference contains useful predictive information.
- Despite the predictive power of Elo ratings, many games remain difficult to classify due to the influence of factors not included in the model.