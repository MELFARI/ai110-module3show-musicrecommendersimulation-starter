import csv
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV file and convert numeric fields."""
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        songs = list(csv.DictReader(csv_file))

    for song in songs:
        song["id"] = int(song["id"])
        song["tempo_bpm"] = int(song["tempo_bpm"])
        for feature in ("energy", "valence", "danceability", "acousticness"):
            song[feature] = float(song[feature])

    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score one song against user preferences and explain the points."""
    score = 0.0
    reasons = []

    categorical_features = (
        ("favorite_genre", "genre", 30.0, "Genre"),
        ("favorite_mood", "mood", 25.0, "Mood"),
    )
    for preference_key, song_key, points, label in categorical_features:
        if user_prefs[preference_key] == song[song_key]:
            score += points
            reasons.append(f"{label} match (+{points:.1f})")
        else:
            reasons.append(f"{label} mismatch (+0.0)")

    numerical_features = (
        ("target_energy", "energy", 1.0, "Energy"),
        ("target_tempo_bpm", "tempo_bpm", 160.0, "Tempo"),
        ("target_valence", "valence", 1.0, "Valence"),
        ("target_danceability", "danceability", 1.0, "Danceability"),
        ("target_acousticness", "acousticness", 1.0, "Acousticness"),
    )
    for preference_key, song_key, feature_range, label in numerical_features:
        difference = abs(song[song_key] - user_prefs[preference_key])
        points = 9.0 * max(0.0, 1.0 - difference / feature_range)
        score += points
        reasons.append(f"{label} closeness (+{points:.1f})")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Return the top-k songs ranked by score with explanations."""
    scored_songs = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored_songs.append((song, score, "; ".join(reasons)))

    scored_songs = sorted(
        scored_songs,
        key=lambda recommendation: recommendation[1],
        reverse=True,
    )
    return scored_songs[:max(k, 0)]
