# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

### Song features

Each `Song` stores its `id`, `title`, `artist`, `genre`, `mood`, `energy`, `tempo_bpm`, `valence`, `danceability`, and `acousticness`. Genre and mood are categorical features; energy, tempo, valence, danceability, and acousticness are numerical. The ID, title, and artist identify or describe the track, but are not currently preference features in the scoring design.

### User profile

The object-oriented `UserProfile` currently stores a favorite genre, favorite mood, target energy, and whether the user likes acoustic music. The dictionary used by the functional scorer stores preferred genre and mood plus target values for energy, tempo, valence, danceability, and acousticness.

### Scoring rule

The scoring recipe gives each song a score out of 100: an exact genre match adds 30 points, an exact mood match adds 25 points, and each numerical feature—energy, tempo, valence, danceability, and acousticness—can add up to 9 points based on closeness to the user's target.

For each numerical feature, calculate its closeness points with:

`feature points × max(0, 1 − |song value − target value| / feature range)`

Use a range of 1 for features from 0 to 1. For tempo, use a consistent 160 BPM range (for example, 40–200 BPM). An exact numerical match earns all 9 points for that feature; values farther from the target earn fewer points. Add the genre, mood, and numerical points to get the final score. A higher total means a closer match.

**Potential bias:** Because genre and mood together contribute 55 points, the recommender may favor songs that match those labels over songs that are closer to the user's numerical preferences. This could narrow recommendations and reduce discovery of songs with a different genre or mood.

`score_song` returns the numeric total together with a list of reasons showing the points earned for each match and numerical feature. `recommend_songs` applies this scorer to every song and includes those reasons with each recommendation.

### Ranking rule

`recommend_songs` sorts songs by score from highest to lowest and returns the top `k` as `(song, score, explanation)` tuples. The first song has the highest score, followed by the next-highest scores. The separate object-oriented `Recommender.recommend` method is still a TODO.
---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Example output for one profile (the CLI generates three random profiles each run, so its output varies):

```text
Top recommendations:

Sunrise City - Score: 98.75
Because: Genre match (+30.0); Mood match (+25.0); Energy closeness (+8.8); Tempo closeness (+8.8); Valence closeness (+8.8); Danceability closeness (+8.9); Acousticness closeness (+8.4)

Gym Hero - Score: 70.24
Because: Genre match (+30.0); Mood mismatch (+0.0); Energy closeness (+7.8); Tempo closeness (+8.4); Valence closeness (+8.6); Danceability closeness (+8.3); Acousticness closeness (+7.2)

Rooftop Lights - Score: 68.30
Because: Genre mismatch (+0.0); Mood match (+25.0); Energy closeness (+8.6); Tempo closeness (+8.8); Valence closeness (+8.9); Danceability closeness (+8.8); Acousticness closeness (+8.1)

Saturday Parade - Score: 42.56
Because: Genre mismatch (+0.0); Mood mismatch (+0.0); Energy closeness (+8.9); Tempo closeness (+8.7); Valence closeness (+8.5); Danceability closeness (+7.8); Acousticness closeness (+8.6)

Night Drive Loop - Score: 40.06
Because: Genre mismatch (+0.0); Mood mismatch (+0.0); Energy closeness (+8.5); Tempo closeness (+8.4); Valence closeness (+6.0); Danceability closeness (+8.4); Acousticness closeness (+8.7)
```

---

## Experiments You Tried

The mood-match contribution was temporarily disabled to compare its effect on ranking. Re-enabling it restores the original scoring scale of up to 100 points.

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this
