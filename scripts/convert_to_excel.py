import pandas as pd

df = pd.read_json(r"D:\CodeAlpha\quotes_scraper\quotes.json")

df.to_excel("quotes_data.xlsx", index=False)

print("JSON converted to Excel successfully!")

