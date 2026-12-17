"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

import random
from typing import Dict, List

from .recommender import load_songs, recommend_songs


def generate_random_profiles(songs: List[Dict]) -> List[Dict]:
    """Generate three random profiles using catalog categories and feature ranges."""
    genres = sorted({song["genre"] for song in songs})
    moods = sorted({song["mood"] for song in songs})

    return [
        {
            "favorite_genre": random.choice(genres),
            "favorite_mood": random.choice(moods),
            "target_energy": round(random.uniform(0.0, 1.0), 2),
            "target_tempo_bpm": random.randint(40, 200),
            "target_valence": round(random.uniform(0.0, 1.0), 2),
            "target_danceability": round(random.uniform(0.0, 1.0), 2),
            "target_acousticness": round(random.uniform(0.0, 1.0), 2),
        }
        for _ in range(3)
    ]


def main() -> None:
    songs = load_songs("data/songs.csv")

    for profile_number, user_prefs in enumerate(generate_random_profiles(songs), start=1):
        recommendations = recommend_songs(user_prefs, songs, k=5)

        print(f"\nProfile {profile_number}: {user_prefs}")
        print(f"\nTop recommendations for Profile {profile_number}:\n")
        for song, score, explanation in recommendations:
            print(f"{song['title']} - Score: {score:.2f}")
            print(f"Because: {explanation}")
            print()


if __name__ == "__main__":
    main()
