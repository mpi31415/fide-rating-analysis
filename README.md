# Chess Player Retention Analysis (FIDE Ratings)

This project explores activity and dropout behavior in amateur chess using FIDE rating data.  
The main question I wanted to answer is:

> **Do players who lose rating points stop playing more often than players who gain points?**

To investigate this, I analysed monthly rating data for **2020**, built simple features (rating changes, active months) and trained a small logistic regression model.  
I also validated the results on **2019** to check if the effect is stable.

---

##  Key Result: The "Sore Loser" Effect

Players with **rating gains** in the first half of the year stay active in H2 about **33%** of the time.

Players with **rating losses** stay active only about **25%**.

<img src="img/sore_loser.png" width="700px">

This ~8 percentage-point gap appears consistently in 2019 and 2020.

---

##  Seasonal Activity

All three rating formats (Standard, Rapid, Blitz) show almost the same yearly pattern with a strong “January spike”.

<img src="img/activity_comparison.png" width="700px">

This motivated the decision to focus on **Standard** only, because Rapid/Blitz contain too many missing values.

---

##  Repository Structure

```text
.
├── data/
│   ├── ratings_2019/
│   │   ├── ratings_2019_part_001.csv
│   │   ├── ratings_2019_part_002.csv
│   │   └── ratings_2019_part_003.csv
│   └── ratings_2020/
│       ├── ratings_2020_part_001.csv
│       ├── ratings_2020_part_002.csv
│       └── ratings_2020_part_003.csv
├── img/
│   ├── activity_comparison.png
│   └── sore_loser.png
├── notebooks/
│   ├── analysis.ipynb      # Main analysis: EDA, features, model, validation
│   └── plots.ipynb         # Visualisations only
├── scripts/
│   └── csv_splitter.py     # Small script to merge/split the Kaggle CSV files
├── .gitignore
├── README.md
└── requirements.txt
```
----
## File Overview

### `notebooks/analysis.ipynb`
Main notebook containing:
- cleaning and reshaping the rating data  
- identifying active players  
- exploring rating changes and the Sore Loser effect  
- training a logistic regression model  
- testing the model on 2019 to check generalisation  

### `notebooks/plots.ipynb`
Helper notebook that generates visualisations used in the analysis and in the accompanying report.

### `scripts/csv_splitter.py`
Utility script to combine or split the Kaggle rating files into manageable yearly datasets.

---

## Data Source

All data comes from the Kaggle dataset:

**Chess FIDE Ratings**  
https://www.kaggle.com/datasets/rohanrao/chess-fide-ratings

To keep the repository small, raw CSV files are not tracked in Git.

---

## How to Run

### Install Requirements
```bash
pip install -r requirements.txt
```

### Start Jupyter
```bash
jupyter lab
```

Then open :
- `notebooks/analysis.ipynb`
- `notebooks/plots.ipynb`

## Short Summary

This project analyses monthly FIDE rating data to understand when amateur chess players stay active or become inactive during the year.  
The focus is on simple, interpretable patterns such as rating changes, seasonal activity, and differences between players who gain or lose rating points.  
A basic logistic regression model is trained on 2020 data to explore whether early-year performance relates to later activity.  
The same approach is applied to 2019 data to check if the observed patterns remain consistent across years.



