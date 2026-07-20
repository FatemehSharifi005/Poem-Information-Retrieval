# Poem Information Retrieval

A simple Information Retrieval (IR) system for English poems using **TF-IDF** and **Cosine Similarity**. The project allows users to search for poems by entering keywords and retrieves the most relevant poems based on textual similarity.

**Dataset:** The project uses a collection of **100 English poems** scraped from the web.

## Features

- Scrape poems from a website
- Preprocess text using NLP techniques
- Convert poems into TF-IDF vectors
- Search poems using cosine similarity
- Rank results by relevance

## Technologies

- Python
- Pandas
- BeautifulSoup
- NLTK
- Scikit-learn

## Project Structure

```
Poem-Information-Retrieval/
│
├── data/
│   └── poems.csv
├── src/
│   ├── scraper.py
│   ├── preprocess.py
│   ├── vectorizer.py
│   └── search_engine.py
├── requirements.txt
└── README.md
```

## Example

Input:

```
love
```

Output:

```
Top Results

1. Sonnet 18
Similarity: 0.71

2. Love's Philosophy
Similarity: 0.63

3. A Red, Red Rose
Similarity: 0.59
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Poem-Information-Retrieval.git
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the search engine:

```bash
python src/search_engine.py
```

## Future Improvements

- Add BM25 ranking
- Support phrase search
- Build a graphical user interface (GUI)
- Use a larger poem dataset

## Data Source

The poem collection was scraped from **PoemHunter** for educational purposes.
