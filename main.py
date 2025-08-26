import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
dates = pd.to_datetime(pd.date_range(start='2023-01-01', periods=365))
tweets = np.random.randint(50, 200, size=365) # Number of tweets per day
sentiment = np.random.normal(0.5, 0.2, size=365) # Sentiment score (0-1, 0.5 neutral)
sentiment = np.clip(sentiment, 0, 1) # Ensure sentiment is within 0-1 range
events = ['Campaign Launch', 'Product Recall', 'New Feature Release', 'Negative PR', 'Holiday Season']
event_dates = pd.to_datetime(['2023-02-15', '2023-04-20', '2023-06-10', '2023-08-25', '2023-12-25'])
event_impact = [-0.15, -0.25, 0.1, -0.1, 0.2] # Impact of events on sentiment
df = pd.DataFrame({'Date': dates, 'Tweets': tweets, 'Sentiment': sentiment})
# Simulate event impact
for i, date in enumerate(event_dates):
    impact_days = 7 # Impact lasts for 7 days
    start_date = date - pd.Timedelta(days=impact_days//2)
    end_date = date + pd.Timedelta(days=impact_days//2)
    mask = (df['Date'] >= start_date) & (df['Date'] <= end_date)
    df.loc[mask, 'Sentiment'] += event_impact[i]
    df.loc[mask, 'Sentiment'] = np.clip(df.loc[mask, 'Sentiment'], 0, 1) # Keep within 0-1
# --- 2. Data Cleaning and Analysis ---
# (Data is already relatively clean due to synthetic generation)
df['Rolling_Avg_Sentiment'] = df['Sentiment'].rolling(window=7).mean() # 7-day rolling average for smoothing
df['Event'] = ''
for i, date in enumerate(event_dates):
    df.loc[df['Date'] == date, 'Event'] = events[i]
# --- 3. Visualization ---
plt.figure(figsize=(14, 7))
plt.plot(df['Date'], df['Rolling_Avg_Sentiment'], label='7-Day Rolling Average Sentiment')
plt.scatter(event_dates, df.loc[df['Date'].isin(event_dates), 'Rolling_Avg_Sentiment'], color='red', label='Events')
for i, txt in enumerate(events):
    plt.annotate(txt, (event_dates[i], df.loc[df['Date'] == event_dates[i], 'Rolling_Avg_Sentiment'].iloc[0]), textcoords="offset points", xytext=(0,10), ha='center')
plt.xlabel('Date')
plt.ylabel('Sentiment Score')
plt.title('Brand Sentiment Trend with Trigger Events')
plt.legend()
plt.grid(True)
plt.tight_layout()
output_filename = 'sentiment_trend.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
plt.figure(figsize=(10,6))
sns.regplot(x='Tweets', y='Sentiment', data=df)
plt.xlabel('Number of Tweets')
plt.ylabel('Sentiment Score')
plt.title('Sentiment vs. Number of Tweets')
plt.grid(True)
plt.tight_layout()
output_filename = 'sentiment_vs_tweets.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")