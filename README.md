<div align="center">

<h1>Practice</h1>

</div>

---

## Overview

Practice is a set of machine learning notebooks: regression, classification and data preprocessing with Pandas and scikit-learn, worked through on small real-world datasets. Each notebook cleans the data, builds a model and checks how well it predicts.

---

## ✨ Key Features

### Regression
- **Linear Regression:** Student scores, salaries and housing prices.
- **Multiple & Polynomial Regression:** More than one feature, and curves instead of lines.
- **Regularization:** Ridge and Lasso to keep models from overfitting.
- **Gradient Descent:** Written from scratch in `gradient_descent.py`.

### Classification
- **Logistic Regression:** Predict car purchases from salary, and which customers will leave.
- **Spam Detection:** Text messages classified with Naive Bayes.
- **Iris & Raisins:** Iris flowers with logistic regression, and raisin varieties with a support vector machine.

### Data Preparation
- **Cleaning & Preprocessing:** Handling missing values, encoding and scaling with Pandas and scikit-learn.
- **Train/Test Split:** Measuring a model on data it hasn't seen.
- **Exercises:** Patient records, social network ads, student scores and weather.

---

## Technical Architecture

Each notebook stands on its own, reading its data from `src/data/`.

```text
Language:             Python 3
Notebooks:            Jupyter
Libraries:            Pandas, NumPy, scikit-learn, Matplotlib
```

### Project Layout

```text
src/
├── data/                 CSV datasets used by the notebooks
├── notebooks/            Regression and classification notebooks
│   └── exercises/        Practice exercises
└── gradient_descent.py   Gradient descent from scratch
```

---

## Setup & Installation

### Prerequisites

* Python 3
* Jupyter Notebook or JupyterLab

### Steps

1. **Clone the Repository**
```bash
git clone https://github.com/MohammadAliUstad/Practice.git
cd Practice
```

2. **Install the Libraries**
```bash
pip install pandas numpy scikit-learn matplotlib jupyter
```

3. **Run**
```bash
jupyter notebook src/notebooks
```

---

## 🤝 Contributing

Pull requests are welcome: fork the repo, make your change on a branch, and open a pull request against `master`.

---

## 📄 License

No license has been chosen for Practice yet, so all rights are reserved for now.

---

## Contact

Found a bug or have an idea? [Open an issue](https://github.com/MohammadAliUstad/Practice/issues) or [send an email](mailto:mohammadaliustad@gmail.com).

Practice is made by [Mohammad Ali Ustad](https://github.com/MohammadAliUstad).
