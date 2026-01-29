import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("quotes_dataset.csv")

print("===== DATASET LOADED SUCCESSFULLY =====")
print("\nFirst 5 Rows:\n")
print(data.head())

print("\n===== DATA INFO =====")
print(data.info())

print("\n===== NULL VALUES =====")
print(data.isnull().sum())

print("\n===== BASIC STATISTICS (Applicable Columns) =====")
print(data.describe(include='all'))

author_count = data['Author'].value_counts()
print("\nTop Authors by Number of Quotes:\n")
print(author_count)

plt.figure(figsize=(10,5))
sns.barplot(x=author_count.head(10).index, y=author_count.head(10).values)
plt.title("Top 10 Authors with Most Quotes")
plt.xlabel("Author")
plt.ylabel("Number of Quotes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_authors.png")
plt.show()

# 2. Most Common Tags
data['Tags'] = data['Tags'].fillna("")

all_tags = []

for tag_list in data['Tags']:
    tags = tag_list.split(",")
    for t in tags:
        t = t.strip()
        if t != "":
            all_tags.append(t)

tags_df = pd.DataFrame(all_tags, columns=["Tag"])
tag_count = tags_df["Tag"].value_counts()

print("\nMost Common Tags:\n")
print(tag_count.head(10))

plt.figure(figsize=(10,5))
sns.barplot(x=tag_count.head(10).index, y=tag_count.head(10).values)
plt.title("Top 10 Most Common Tags")
plt.xlabel("Tags")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_tags.png")
plt.show()

print("\n===== EDA COMPLETED SUCCESSFULLY =====")
print("Generated Files:")
print("1) top_authors.png")
print("2) top_tags.png")
