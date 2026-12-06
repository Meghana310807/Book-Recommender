# 📚 Book Recommender System

An end-to-end **item-based collaborative filtering** recommender built on 1.15M+ book ratings, served through a **Flask** web app.



---

## Features

- **Item-based collaborative filtering:** recommends books that were rated similarly by the same readers, using **cosine similarity** on a book × user rating matrix.
- **Sparsity reduction:** keeps only active users (more than 200 ratings) and well-rated books (at least 50 ratings from those users).
- **Cold-start handling:** a popularity-based fallback (top 50 books by average rating, minimum 250 ratings) for new users and books not in the model.
- **Fast serving:** the similarity matrix is precomputed offline, saved to disk, and loaded into memory once when the app starts.

---

## How it works

```
Ratings.csv + Books.csv
        │
        ▼
Merge on ISBN  →  EDA (62%+ implicit zero ratings)
        │
        ├──► Popularity model (top 50)  ──────────────┐
        │                                              │
        ▼                                              │
Filter active users & popular books                    │
        │                                              │
        ▼                                              │
Pivot to book × user matrix                            │
        │                                              │
        ▼                                              │
Cosine similarity (book × book)                        │
        │                                              │
        ▼                                              ▼
Save to model/ (.npy + .pkl)  ──►  Flask app loads once at startup
                                          │
                                          ▼
                       Book found? → top 5 similar books
                       Not found?  → popular books (cold start)
```

**Cosine similarity** between two books' rating vectors A and B:

```
sim(A, B) = (A · B) / (|A| × |B|)
```

---

## Dataset

[Book Recommendation Dataset (Kaggle)](https://www.kaggle.com/datasets/arashnic/book-recommendation-dataset), based on Book-Crossing:

| File | Rows | Used for |
|---|---|---|
| Books.csv | ~271K | Title, author, cover image |
| Ratings.csv | ~1.15M | User–book ratings (0 = implicit, 1–10 = explicit) |
| Users.csv | ~279K | Not used by the model |

The raw CSVs are not included in this repo. Download them into `data/` to rebuild the model.

---

## Tech stack

Python · pandas · NumPy · scikit-learn · Flask · Jinja2 · Bootstrap · Gunicorn · Render

---

## Project structure

```
book-recommender/
├── app.py                      # Flask app: routes + recommendation logic
├── templates/
│   └── index.html              # Search page, results and top-50 list
├── model/                      # Precomputed artifacts loaded at startup
│   ├── similarity.npy          # Book × book cosine similarity matrix
│   ├── titles.pkl              # Book titles in matrix order
│   ├── popular.pkl             # Top 50 popular books (cold-start fallback)
│   └── books_meta.pkl          # Author and cover image per title
├── notebooks/
│   └── model_building.ipynb    # EDA, popularity model, filtering, similarity
├── requirements.txt
└── .gitignore
```

---

## Run locally

```bash
git clone https://github.com/Meghana310807/Book-Recommender.git
cd book_reco
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

To rebuild the model, put the Kaggle CSVs in `data/`, install `pandas scikit-learn jupyter`, and run `notebooks/model_building.ipynb`.

---

## Deployment

Deployed on **Render** as a Python web service:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

---

## Example

Input: **Harry Potter and the Chamber of Secrets (Book 2)**

| Recommendation | Similarity |
|---|---|
| Harry Potter and the Prisoner of Azkaban (Book 3) | 0.603 |
| Harry Potter and the Goblet of Fire (Book 4) | 0.572 |
| Harry Potter and the Sorcerer's Stone (Paperback) | 0.482 |
| Harry Potter and the Sorcerer's Stone (Book 1) | 0.445 |
| Harry Potter and the Order of the Phoenix (Book 5) | 0.354 |

The model learned that these books belong together purely from reader behaviour, without any information about the books' content.

---

## Future improvements

- Mean-centre ratings (adjusted cosine) to remove harsh vs generous rater bias
- Merge different editions of the same book into one title
- Treat implicit (0) ratings as a weak positive signal
- Compare with matrix factorization (SVD)
- Offline evaluation with precision@k
- Fuzzy title search to handle typos
