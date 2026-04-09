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

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### 🍿 YOUR LOG")
    st.write("Keep track of your cinematic journey here.")
    st.markdown("---")
    st.markdown("### 🛡️ PRIVACY")
    st.write("We use local similarity matching to protect your data.")
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: #444; font-size: 0.8rem;'>CineMatch v2.0</p>", unsafe_allow_html=True)

# --- MAIN UI ---
st.markdown('<div class="hero-container">', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">CINEMATCH</h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">Unlimited recommendations. Personal to you.</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Search section - Now directly handled by CSS for perfect centering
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

            st.markdown(f"<h3 style='margin-top: 2rem;'>🎯 Because you liked <b>{close_match}</b>...</h3>", unsafe_allow_html=True)
            
            # Recommendation output
            for i, (movie_index, score) in enumerate(sorted_similar_movies):
                movie = movies_data.iloc[movie_index]
                title = movie['title']
                homepage = movie['homepage']
                
                # The Card Wrap
                st.markdown(f"""
                <div class="movie-card">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div>
                            <h2 style="margin: 0; color: #fff; font-family: 'Bebas Neue', cursive; font-size: 2.2rem; letter-spacing: 1px;">{title}</h2>
                            <p style="color: #999; font-weight: 400; font-size: 0.9rem; margin-bottom: 15px;">{movie['tagline'] if movie['tagline'] else 'Netflix Original Recommendation'}</p>
                        </div>
                        <div>
                            <span class="match-score">{int(score*100)}% Match</span>
                        </div>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 10px;">
                        <div>
                            <p class="metric-label">Genres</p>
                            <p class="metric-value">{movie['genres']}</p>
                            <p class="metric-label" style="margin-top:10px;">Director</p>
                            <p class="metric-value">{movie['director']}</p>
                        </div>
                        <div>
                            <p class="metric-label">Starring</p>
                            <p class="metric-value">{movie['cast'][:100]}...</p>
                            <p class="metric-label" style="margin-top:10px;">Year</p>
                            <p class="metric-value">{str(movie['release_date'])[:4] if 'release_date' in movie else 'N/A'}</p>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                # Netflix Call to Action - Now Inside the Card
                if pd.notna(homepage) and homepage != '':
                    st.markdown(f"""
                    <div style="margin-top: 20px;">
                        <a href="{homepage}" target="_blank" style="
                            text-decoration: none;
                            background-color: #E50914;
                            color: white;
                            padding: 12px 30px;
                            border-radius: 4px;
                            font-weight: 700;
                            font-size: 0.9rem;
                            display: inline-block;
                            letter-spacing: 1px;
                        ">▶ WATCH DETAILS</a>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)

        else:
            st.error("🔍 We couldn't find that exact movie. Please check your spelling or try another title!")
            st.info("💡 Hint: Try 'Avater' or 'Batman' to see how logic handles close matches.")

