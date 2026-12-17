# Model Card: Weighted Music Recommender Simulation

## 1. Model Name

**Weighted Music Recommender Simulation**

## 2. Intended Use

This project is a CLI-first classroom simulation that scores songs in a small catalog against a user-provided taste profile and ranks them from highest to lowest score. It assumes the user can describe preferences through a favorite genre and mood, as well as target values for numerical features such as energy and tempo.

The project is intended for learning and experimentation, not for use as a production recommendation service or for making decisions about real users.

## 3. How the Model Works

Each song is described by genre, mood, energy, tempo, valence, danceability, and acousticness. The CLI's taste profile supplies a preferred genre and mood and target values for all five numerical features.

The scoring rule awards 30 points for an exact genre match and 25 points for an exact mood match. Each numerical feature can contribute up to 9 points, with more points awarded when the song's value is closer to the user's target. Values from 0 to 1 use a feature range of 1; tempo uses a consistent 160 BPM range. The feature points are added to produce a score out of 100. The recommender scores every song, sorts the catalog by score from highest to lowest, and returns the top five with explanations of the points earned.

Compared with the starter project, the simulation now loads songs from a CSV file, converts its numerical columns to numeric types, applies the defined scoring rule, ranks songs, and displays explanations in the command-line output.

## 4. Data

The catalog contains 18 songs: the original 10 tracks plus 8 additional tracks. The songs cover genres including pop, lofi, rock, ambient, jazz, synthwave, indie pop, reggae, classical, country, metal, funk, soul, blues, and dream pop. Moods include happy, chill, intense, relaxed, moody, focused, nostalgic, serene, hopeful, rebellious, playful, romantic, melancholic, and dreamy.

This is a small example catalog, and its genres and moods are not evenly represented. The data describes tracks with a handful of labels and audio-style numerical features; it does not capture every aspect of musical taste, such as lyrics, language, instrumentation, listening context, or a user's listening history and feedback.

## 5. Strengths

The recommender applies the same scoring rule to each song and ranks results consistently. Its explanations show how genre, mood, and numerical closeness contribute to a score, making the results relatively easy to understand. In the tested example, the song matching both the preferred genre and mood and having close numerical feature values ranked first.

Genre and mood are deliberately given more weight than any single numerical feature. This can produce intuitive results when those categories are important to a listener, though their importance is a design choice and will not be the same for every person.

## 6. Limitations and Bias

Although artist names are present in the song data, the scoring rule does not use artist preference. It also ignores song IDs for scoring, as IDs only identify tracks. As a result, the system cannot specifically recommend more music by a user's favorite artist.

Genre and mood together contribute 55 of the 100 possible points. This can cause songs with matching labels to rank above songs that better match the user's numerical targets, potentially limiting discovery of music with a different genre or mood. This weighting may overemphasize those preferences for some listeners. The small catalog and uneven representation of genres and moods can further constrain the recommendations.

## 7. Evaluation

The CLI was tested with a profile preferring pop and happy songs, with target energy 0.8, tempo 121 BPM, valence 0.82, danceability 0.8, and acousticness 0.25. The top result was “Sunrise City,” which matched both preferred categories and was close to the numerical targets. The next results included “Gym Hero” and “Rooftop Lights,” reflecting the strong contribution of genre and mood matches.

Automated tests check that individual song scores and their explanations follow the scoring rule, and that recommendations are returned in descending score order with the requested top-`k` limit. Evaluation has focused on this sample profile and these functional checks; it does not establish that the weights will suit a broad range of listeners.

## 8. Future Work

Future improvements could make the scoring more balanced and allow users to choose which criteria matter most to them. The system could also accept artist preferences and use more varied profiles when evaluating its recommendations.

## 9. Personal Reflection

This project showed that a recommender's results depend on how its features are weighted. There is no single weighting scheme that will suit every listener or goal. The weights need to be tested and adjusted to reflect the preferences the system is intended to serve.
