import streamlit as st
import pandas as pd
import numpy as np
import pickle
import requests

def fetch_poster(movie_name):
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey=7589d64a"

    response = requests.get(url)
    data = response.json()

    if data["Response"] == "True":
        return data["Poster"]
    else:
        return None
print(fetch_poster("Interstellar"))

def recommender(name):
    movie_index = np.where(movie_list == name)[0][0]
    distances = similarity[movie_index]
    movie_lists = sorted(enumerate(distances), reverse=True, key=lambda x: x[1])[1:6]

    rm = []
    for i in movie_lists:
        movie_id = i[0]

        rm.append(movie_list[i[0]])
    return rm

movies = pickle.load(open('movie_list.pkl', 'rb'))
movie_list = movies['title'].values
similarity = pickle.load((open("similarity.pkl","rb")))

st.title("🎬 Movie Recommendation System")
selected_movie = st.selectbox("🍿 Your Personal Movie Recommender",movie_list,placeholder='Type to search...')
if st.button("Recommend"):
    recommended_movie_names = recommender(selected_movie)
    count = 1
    for i in recommended_movie_names:
        st.write(f"{count}. {i}")
        count+=1
        poster = fetch_poster(i)
        st.image(poster)