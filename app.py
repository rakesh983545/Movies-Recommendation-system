import streamlit as st
import nltk
import sklearn
import pandas as pd
import pickle 
import joblib

st.title("welcome to Rakesh movie system")

with open("movies.pkl", "rb") as m:
    movies=pickle.load(m)

similarity = joblib.load("similarity.joblib")


movie_names = movies["title"].values

def recommend(name_movie):
    movie_index = movies[movies["title"] == name_movie].index[0]

    recommendations = similarity[movie_index]

    movies_list = sorted(
        enumerate(recommendations),
        reverse=True,
        key=lambda x: x[1]) [1:6]
    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

name_movie = st.selectbox("Enter a movie name:", movie_names)

if st.button("Recommend"):
    r=recommend(name_movie)
    st.write("Recommended movies are:")
    for i in r:
        st.write(i)
