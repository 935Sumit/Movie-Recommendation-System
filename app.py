import streamlit as st
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration
st.set_page_config(
    page_title="CineMatch | Premium Recommender",
    page_icon="🎬",
    layout="centered",      # Switched to centered layout for better focus
    initial_sidebar_state="expanded"
)

from ui_utils import render_sidebar, render_hero, render_movie_card, render_result_header

# --- LOAD EXTERNAL UI STYLES ---
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css("style.css")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("movies.csv")
    selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
    for feature in selected_features:
        df[feature] = df[feature].fillna('')
    return df

movies_data = load_data()

# Model logic cached for performance
@st.cache_resource
def get_similarity_matrix(df):
    def combine_features(row):
        return (str(row['genres']) + " ") * 3 + \
               (str(row['director']) + " ") * 3 + \
               (str(row['cast']) + " ") * 2 + \
               (str(row['keywords']) + " ") * 2 + \
               str(row['tagline'])
    
    combined = df.apply(combine_features, axis=1).str.lower()
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), max_features=5000)
    vectors = vectorizer.fit_transform(combined)
    return cosine_similarity(vectors)

similarity = get_similarity_matrix(movies_data)

# --- UI RENDERING ---
render_sidebar()
render_hero()

# Search section - Optimized centering
user_movie = st.text_input("READY TO WATCH?", placeholder="Enter a movie you love...")

if user_movie:
    with st.spinner("✨ Analyzing cinematic patterns..."):
        movie_list = movies_data['title'].tolist()
        match = difflib.get_close_matches(user_movie, movie_list, n=3, cutoff=0.5)

        if match:
            close_match = match[0]
            index = movies_data[movies_data.title == close_match].index[0]
            similarity_scores = list(enumerate(similarity[index]))
            sorted_similar_movies = sorted(similarity_scores, key=lambda x: x[1], reverse=True)[1:7]

            # Use utility for header
            render_result_header(close_match)
            
            # Use utility for clean card rendering
            for i, (movie_index, score) in enumerate(sorted_similar_movies):
                movie = movies_data.iloc[movie_index]
                render_movie_card(movie, score)

        else:
            st.error("🔍 We couldn't find that exact movie. Please check your spelling or try another title!")
            st.info("💡 Hint: Try 'Avater' or 'Batman' to see how logic handles close matches.")

