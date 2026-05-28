import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("quotes_data.xlsx")

author_counts = df["Author"].value_counts().head(10)

plt.figure(figsize=(10, 6))

author_counts.plot(kind="bar")

plt.title("Top 10 Authors by Number of Quotes")

plt.xlabel("Authors")

plt.ylabel("Number of Quotes")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("authors_bar_chart.png")

plt.show()

all_tags = []

for tags in df["Tags"]:
    tag_list = str(tags).split(",")
    
    for tag in tag_list:
        all_tags.append(tag.strip())

tag_series = pd.Series(all_tags)

top_tags = tag_series.value_counts().head(5)

plt.figure(figsize=(8, 8))

top_tags.plot(kind="pie", autopct="%1.1f%%")

plt.title("Top 5 Most Used Tags")

plt.ylabel("")

plt.tight_layout()

plt.savefig("tags_pie_chart.png")

plt.show()

print("Charts created successfully!")