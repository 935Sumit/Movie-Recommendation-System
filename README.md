# 🎬 CineMatch: AI-Powered Movie Recommender

CineMatch is a high-precision, Content-Based Movie Recommendation System. It leverages state-of-the-art Natural Language Processing (NLP) techniques to analyze cinematic patterns and deliver personalized movie suggestions with a premium Netflix-style user experience.

![Demo Screenshot](https://via.placeholder.com/800x400.png?text=CineMatch+Interface+Overview)

## 🚀 Features

- **High-Precision Matching**: Uses TF-IDF Vectorization and Cosine Similarity to find movies with similar genres, directors, cast, and taglines.
- **Intelligent Search**: Integrated fuzzy matching (via `difflib`) allows the system to find the correct movie even if you make a typo.
- **Netflix-Style UI**: A beautiful, dark-themed interface built with Streamlit, featuring glassmorphism, Bebas Neue typography, and a "Match %" indicator.
- **Direct Links**: Instant access to official websites or IMDb details via integrated "Watch Details" buttons.
- **Clean Architecture**: Fully modularized code with separation between logic, UI components, and styling.

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **Data Processing**: [Pandas](https://pandas.pydata.org/)
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/)
- **Styling**: Vanilla CSS3 (External)
- **NLP**: TF-IDF & Cosine Similarity

## 🏗️ Project Structure

```text
├── app.py              # Main application entry point & ML logic
├── ui_utils.py         # Modular UI components (Hero, Cards, Sidebar)
├── style.css           # External Netflix-style stylesheet
├── movies.csv          # TMDB Dataset (4800+ movies)
└── README.md           # Project documentation
```

## ⚙️ Installation & Usage

1. **Clone the repository**:
   ```bash
   git clone https://github.com/935Sumit/Movie-Recommendation-System.git
   cd Movie-Recommendation-System
   ```

2. **Install dependencies**:
   ```bash
   pip install streamlit pandas scikit-learn
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

## 🧠 How it Works

1. **Data Preprocessing**: The system cleans the TMDB dataset and fills missing values.
2. **Feature Engineering**: Important features (Genres, Director, Cast, Keywords) are combined into a single "weighted" string. Genres and Directors are given extra weight by repeating them in the text structure.
3. **Vectorization**: The `TfidfVectorizer` converts the text into a numerical matrix, removing English stop-words and identifying N-gram phrases (e.g., "Science Fiction").
4. **Similarity Calculation**: `Cosine Similarity` is used to calculate the mathematical distance between movies. The closer the distance, the higher the match percentage!

---
Developed with ❤️ for Movie Lovers.