import pandas as pd

print("Script started...")

fake_df = pd.read_csv("Fake.csv")
true_df = pd.read_csv("True.csv")

fake_df['label'] = 0
true_df['label'] = 1

fake_df = fake_df[['text', 'label']]
true_df = true_df[['text', 'label']]

combined_df = pd.concat([fake_df, true_df])
combined_df = combined_df.sample(frac=1).reset_index(drop=True)

combined_df.to_csv("fake_news.csv", index=False)

print("✅ fake_news.csv created successfully!")
