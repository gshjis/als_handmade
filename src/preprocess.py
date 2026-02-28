import pandas as pd
import os

# os.mkdir("src/dicts")
# os.mkdir("src/tables")

df = pd.read_csv('src/tables/rating.csv')

df.info()


df.userId = df.userId - 1

unique_movie_ids = set(df.movieId.values)
movie2idx = {}
count = 0
for movie_id in unique_movie_ids:
  movie2idx[movie_id] = count
  count += 1

df['movie_idx'] = df.apply(lambda row: movie2idx[row.movieId], axis=1)

df = df.drop(columns=['timestamp'])

df.to_csv('src/tables/edited_rating.csv', index=False)
print("DONE")