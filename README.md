# 🏨 Aspect-Based Sentiment Analysis on Hotel Reviews  

## 📘 Overview  
This project performs **Aspect-Based Sentiment Analysis (ABSA)** on hotel reviews to identify customer opinions about specific hotel aspects — such as **Cleanliness**, **Comfort**, **Staff**, **Food**, **Wi-Fi**, and more.  

We transform reviews into **aspect-level datasets** and train multiple machine learning models (TF-IDF + Logistic Regression, Linear SVC, etc.) to predict **positive**, **negative**, or **neutral** sentiments for each aspect.

---

## 📂 Folder Structure  
```
HOTEL-ASPECT-SENTIMENT/
│
├── data/                          # Raw and processed datasets
│   ├── hotel_reviews.csv
│   ├── hotel_reviews_cleaned.csv
│   └── aspect_level_dataset.csv
│
├── models/                        # Saved baseline models
├── models_svc/                    # Saved SVC models (per aspect)
│
├── notebooks/                     # All experiment and training notebooks
│   ├── 01_environment_setup.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   ├── 04_aspect_evaluation.ipynb
│   ├── 05_demo_predictions.ipynb
│   ├── 06_baseline_predictions.ipynb
│   ├── 07_eval_classweight.ipynb
│   ├── 08_eval_tfidf_tuned.ipynb
│   ├── 09_eval_lemmatized.ipynb
│   ├── 10_eval_linearSVC.ipynb
│   ├── 11_compare_experiments.ipynb
│   ├── 12_train_linearSVC.ipynb
│   └── 13_predict_best_model.ipynb
│
├── outputs/                       # Model summaries, charts, confusion matrices
│
├── slides/                        # Poster & presentation slides
│   ├── poster.pdf
│   └── demo.pptx
│
├── writeup/                       # Final report or documentation
│   └── report.pdf
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Setup Instructions  

### 🔧 Create Virtual Environment  
```bash
python -m venv venv
venv\Scripts\activate     # For Windows
source venv/bin/activate    # For Mac/Linux
```

### 📦 Install Dependencies  
```bash
pip install -r requirements.txt
```

### ▶️ Run Jupyter Notebook  
```bash
jupyter notebook
```

---

## 📊 Project Workflow  

**1️⃣ Data Loading & Cleaning**  
- Dataset from Kaggle (*Hotel Reviews — Aspects, Sentiments, and Topics*)  
- Removed null/duplicate reviews  
- Mapped sentiments (`positive`, `negative`, `neutral`)  

**2️⃣ Aspect Extraction**  
- Converted 23,113 hotel reviews → 36,902 aspect-level rows  
- 21 unique hotel aspects identified  

**3️⃣ Feature Engineering**  
- TF-IDF Vectorizer (`max_features=5000`, `ngram_range=(1,2)`)  
- Lemmatization with spaCy (optional)  

**4️⃣ Model Training & Evaluation**  
| Model | Description | Accuracy | F1 Score |
|--------|--------------|----------|-----------|
| Logistic Regression (Baseline) | TF-IDF + One-Vs-Rest | 0.8416 | 0.527 |
| Linear SVC | Best performing model | 0.8415 | 0.579 |
| TF-IDF Tuned | min_df=5, max_df=0.9 | 0.8374 | 0.535 |
| Lemmatized Text | Cleaned input text | 0.8391 | 0.526 |
| Class Weight Balanced | For imbalance handling | 0.6941 | 0.483 |

---

## 🧠 Aspect-Wise Performance (Best Model: Linear SVC)  
| Aspect | Accuracy | Macro F1 |
|---------|-----------|-----------|
| Clean | 0.93 | 0.62 |
| Location | 0.90 | 0.48 |
| Comfort | 0.89 | 0.59 |
| Staff | 0.89 | 0.56 |
| Room | 0.89 | 0.61 |
| Beach | 0.92 | 0.48 |
| Bar | 0.66 | 0.42 |
| Wi-Fi | 0.80 | 0.40 |

---

## 📈 Visual Results  
### 🔹 Confusion Matrix — Clean Aspect  
![Confusion Matrix](outputs/confusion_matrix_clean_test.png)

### 🔹 Per-Aspect Accuracy Comparison  
![Aspect Accuracy](outputs/aspect_accuracy_comparison.png)

### 🔹 Experiment Comparison (Accuracy vs F1)  
![Accuracy vs F1](outputs/experiment_results/experiment_comparison_grouped.png)

### 🔹 Per-Aspect Line Comparison (Across Experiments)  
![Line Comparison](outputs/experiment_results/per_aspect_line_comparison.png)

---

## 🧩 Example Prediction  
```
Review: "The room was very clean and comfortable."
Aspect | Sentiment | Confidence
--------------------------------
Clean  | Positive  | 97.3%
Room   | Positive  | 98.9%
Comfort| Positive  | 98.9%
```

---

## 🧰 Tools & Libraries  
- Python 3.11  
- pandas, numpy  
- scikit-learn  
- matplotlib, seaborn, joblib  
- spaCy (for lemmatization)  
- Jupyter Notebook  

---

## 🚀 Future Work  
- Integrate BERT/transformers for deeper context understanding  
- Visualize sentiment heatmaps for each aspect  
- Expand dataset to multi-language reviews  

---

## 🪧 Poster & Reports  
- 📄 [Poster (A3)](slides/poster.pdf)  
- 🎞️ [Presentation Demo](slides/demo.pptx)  
- 🧾 [Final Report](writeup/report.pdf)

---

## 🏁 Conclusion  
Aspect-Based Sentiment Analysis provides fine-grained insights into customer satisfaction and dissatisfaction across multiple hotel service aspects — helping hotel management make data-driven improvements.

---

