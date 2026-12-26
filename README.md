# Movie Success Prediction

This project explores the relationship between movie characteristics and box office performance using the TMDB 5000 Movies dataset. Decision Tree and K-Nearest Neighbors (KNN) classifiers are compared to determine whether a movie's revenue exceeds its production budget.

## Dataset

The original dataset contains 4,803 movies and 20 features. After data cleaning, 3,209 movies were included in the analysis.

[TMDB 5000 Movie Dataset - Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

## Methodology

- Data cleaning and preprocessing
- Missing value and outlier analysis
- Exploratory data analysis and visualization
- Pearson correlation analysis
- Stratified train-test split (80/20)
- Feature standardization for KNN
- Model training and performance evaluation

## Model Performance

| Metric | Decision Tree | KNN |
|---|---:|---:|
| Test Accuracy | 79.13% | 76.48% |
| Macro Precision | 0.718 | 0.670 |
| Macro Recall | 0.653 | 0.638 |
| Macro F1-score | 0.671 | 0.649 |

The Decision Tree achieved better overall test performance under the selected model settings. However, both models showed limitations in identifying the minority class.

## Visualizations

### Correlation Matrix

![Correlation Matrix](figures/korelasyon_matrisi.png)

### Model Performance Comparison

![Model Performance](figures/model_performans_karsilastirmasi.png)

## How to Run

1. Download `tmdb_5000_movies.csv` from the Kaggle dataset page.
2. Place the CSV file in the project's root directory.
3. Install the required libraries and run the script:

```bash
pip install -r requirements.txt
python film_analizi.py
```

## Limitations

Revenue exceeding production budget is used as a simplified indicator of financial success, not actual profitability. Since popularity and audience ratings are post-release features, this project is not intended for pre-release box office prediction.

## Technologies

Python, Pandas, Matplotlib, Seaborn, Scikit-learn, VS Code and GitHub Copilot.

## Documentation

- [Project Report (Turkish)](docs/Film_Analizi_Raporu.pdf)
- [GitHub Copilot Prompts](docs/Copilot_Promptlari.md)

## Author

Pelin Yılmaz