import pytest

from src.recommender import (
    Song,
    UserProfile,
    Recommender,
    recommend_songs,
    score_song,
)

def make_small_recommender() -> Recommender:
    songs = [
        Song(
            id=1,
            title="Test Pop Track",
            artist="Test Artist",
            genre="pop",
            mood="happy",
            energy=0.8,
            tempo_bpm=120,
            valence=0.9,
            danceability=0.8,
            acousticness=0.2,
        ),
        Song(
            id=2,
            title="Chill Lofi Loop",
            artist="Test Artist",
            genre="lofi",
            mood="chill",
            energy=0.4,
            tempo_bpm=80,
            valence=0.6,
            danceability=0.5,
            acousticness=0.9,
        ),
    ]
    return Recommender(songs)


def test_recommend_returns_songs_sorted_by_score():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    results = rec.recommend(user, k=2)

    assert len(results) == 2
    # Starter expectation: the pop, happy, high energy song should score higher
    assert results[0].genre == "pop"
    assert results[0].mood == "happy"


def test_explain_recommendation_returns_non_empty_string():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    song = rec.songs[0]

    explanation = rec.explain_recommendation(user, song)
    assert isinstance(explanation, str)
    assert explanation.strip() != ""


def test_score_song_returns_weighted_score_and_feature_reasons():
    preferences = {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.6,
        "target_tempo_bpm": 78,
        "target_valence": 0.64,
        "target_danceability": 0.69,
        "target_acousticness": 0.38,
    }
    song = {
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8,
        "tempo_bpm": 118,
        "valence": 0.84,
        "danceability": 0.79,
        "acousticness": 0.18,
    }

    score, reasons = score_song(preferences, song)

    assert score == pytest.approx(91.45)
    assert reasons == [
        "Genre match (+30.0)",
        "Mood match (+25.0)",
        "Energy closeness (+7.2)",
        "Tempo closeness (+6.8)",
        "Valence closeness (+7.2)",
        "Danceability closeness (+8.1)",
        "Acousticness closeness (+7.2)",
    ]


def test_recommend_songs_returns_top_k_sorted_with_reasons():
    preferences = {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.8,
        "target_tempo_bpm": 120,
        "target_valence": 0.9,
        "target_danceability": 0.8,
        "target_acousticness": 0.2,
    }
    best_song = {
        "title": "Best Match",
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8,
        "tempo_bpm": 120,
        "valence": 0.9,
        "danceability": 0.8,
        "acousticness": 0.2,
    }
    other_song = {
        "title": "Other Track",
        "genre": "jazz",
        "mood": "relaxed",
        "energy": 0.4,
        "tempo_bpm": 80,
        "valence": 0.5,
        "danceability": 0.4,
        "acousticness": 0.8,
    }

    results = recommend_songs(preferences, [other_song, best_song], k=1)

    assert len(results) == 1
    song, score, explanation = results[0]
    assert song == best_song
    assert score == pytest.approx(100.0)
    assert "Genre match (+30.0)" in explanation
    assert "Mood match (+25.0)" in explanation
