import streamlit as st
import pandas as pd

def render_sidebar():
    """Renders the sidebar components."""
    with st.sidebar:
        st.markdown("### 🍿 YOUR LOG")
        st.write("Keep track of your cinematic journey here.")
        st.markdown("---")
        st.markdown("### 🛡️ PRIVACY")
        st.write("We use local similarity matching to protect your data.")
        st.markdown("---")
        st.markdown("<p style='text-align: center; color: #444; font-size: 0.8rem;'>CineMatch v2.0</p>", unsafe_allow_html=True)

def render_hero():
    """Renders the hero landing section."""
    st.markdown('<div class="hero-container">', unsafe_allow_html=True)
    st.markdown('<h1 class="hero-title">CINEMATCH</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-subtitle">Unlimited recommendations. Personal to you.</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

def render_result_header(movie_title):
    """Renders the sub-header for recommendations."""
    st.markdown(f"<h3 style='margin-top: 2rem; text-align: center;'>🎯 Because you liked <b>{movie_title}</b>...</h3>", unsafe_allow_html=True)

def render_movie_card(movie, score):
    """Renders a single movie recommendation card."""
    title = movie['title']
    homepage = movie['homepage']
    tagline = movie['tagline'] if movie['tagline'] else 'Netflix Original Recommendation'
    genres = movie['genres']
    director = movie['director']
    cast = movie['cast'][:100] + "..."
    year = str(movie['release_date'])[:4] if 'release_date' in movie else 'N/A'
    match_pct = int(score * 100)

    # Card Body
    st.markdown(f"""
    <div class="movie-card">
        <div style="display: flex; justify-content: space-between; align-items: start;">
            <div>
                <h2 style="margin: 0; color: #fff; font-family: 'Bebas Neue', cursive; font-size: 2.2rem; letter-spacing: 1px;">{title}</h2>
                <p style="color: #999; font-weight: 400; font-size: 0.9rem; margin-bottom: 15px;">{tagline}</p>
            </div>
            <div>
                <span class="match-score">{match_pct}% Match</span>
            </div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 10px;">
            <div>
                <p class="metric-label">Genres</p>
                <p class="metric-value">{genres}</p>
                <p class="metric-label" style="margin-top:10px;">Director</p>
                <p class="metric-value">{director}</p>
            </div>
            <div>
                <p class="metric-label">Starring</p>
                <p class="metric-value">{cast}</p>
                <p class="metric-label" style="margin-top:10px;">Year</p>
                <p class="metric-value">{year}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Call to Action Button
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
