import requests
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.decomposition import PCA
from nltk.corpus import stopwords
from nltk.tokenize import RegexpTokenizer
import pandas as pd
from sklearn.preprocessing import normalize
headers = {
    "authority": "finance.yahoo.com",
    "method": "GET",
    "path": "/quote/AAPL/news/",
    "scheme": "https",
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "en-US,en;q=0.9,es;q=0.8,id;q=0.7",
    "cache-control": "max-age=0",
    "priority": "u=0, i",
    "referer": "https://www.google.com/",
    "sec-ch-ua": '"Google Chrome";v="154", "Chromium";v="154", "Not_A Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.8037.99 Safari/537.36"
}
nasdaq_stocks = [
    ("NVDA", "Nvidia"),
    ("AAPL", "Apple"),
    ("MSFT", "Microsoft"),
    ("AMZN", "Amazon"),
    ("GOOGL", "Alphabet"),
    ("GOOG", "Alphabet"),
    ("META", "Meta"),
    ("AVGO", "Broadcom"),
    ("TSLA", "Tesla"),
    ("PLTR", "Palantir"),
    ("NFLX", "Netflix"),
    ("AMD", "AMD"),
    ("COST", "Costco"),
    ("SBUX", "Starbucks"),
    ("ADBE", "Adobe")
]
stop_words = stopwords.words('english')
news_titles = []
for stock in nasdaq_stocks:

    url = f"https://feeds.finance.yahoo.com/rss/2.0/headline?s={stock[0]}&region=US&lang=en-US"

    response = requests.get(url,headers=headers)
    root = ET.fromstring(response.content)
    
    for item in root.findall(".//item"):
        title = item.findtext("title")
        desc = item.findtext('description')
        if (stock[1].lower() in title.lower() or f'{stock[1].lower()}\'s' in title.lower() or stock[0] in title):
            news_titles.append(title + ' | '+ desc)
    #time.sleep(0.1)
def complete_tokenization(S):
    fin_pattern = r'\w+(?:-\w+)*|\$\d+(?:\.\d+)?[BMKbmk]?|\d+(?:\.\d+)?%'
    tokenizer = RegexpTokenizer(fin_pattern)
    S = tokenizer.tokenize(S)
    S = [word for word in S if word not in stop_words]
    return S
news_titles = pd.DataFrame(news_titles)
news_titles.map(complete_tokenization)
print(news_titles.shape)

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
import nltk.sentiment.vader as vader
print(news_titles.reset_index())

X_train, X_test = train_test_split(news_titles.to_numpy(), test_size=0.15)
print(X_train)
print(X_test)
cv = CountVectorizer()
X_train_counts = cv.fit_transform(X_train.flatten())
tfidf = TfidfTransformer()
X_train_tf = tfidf.fit_transform(X_train_counts)
X_train_norm = normalize(X_train_tf,'l2')
from sklearn.cluster import KMeans
df = pd.DataFrame()
from sklearn.metrics import silhouette_score
from sklearn.cluster import KMeans

for k in range(2, 8):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = model.fit_predict(X_train_norm)

    score = silhouette_score(X_train_norm, labels)
    print(f"K={k}, Silhouette Score={score:.3f}")

pca = PCA(n_components=2, random_state=42)

pca_coordinates = pca.fit_transform(X_train_tf.toarray())

# Save coordinates back to the dataframe
df["x"] = pca_coordinates[:, 0]
df["y"] = pca_coordinates[:, 1]
df['cluster'] = labels


plt.figure(figsize=(10, 7))
sns.scatterplot(
    data=df,
    x="x",
    y="y",
    hue="cluster",
    palette="viridis",
    style="cluster",
    s=100,  # Marker size
)




plt.title("TF-IDF Text Clusters (PCA Reduced to 2D)", fontsize=14)
plt.xlabel("PCA Component 1")
plt.ylabel("PCA Component 2")
plt.legend(title="Cluster ID")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()