import requests
from datetime import datetime
import openai

OPENAI_API_KEY = " [REMOVED-SECRET]"
SERPER_API_KEY = "5e9a2412482d7841c219445db6a17ab832daa458"
url = "https://google.serper.dev/search"
today = datetime.now().strftime("%B %d, %Y")

glp1_queries = [
    'site:linkedin.com/in "GLP-1" OR "Ozempic" MD OR NP',
    'site:twitter.com "prescribing Ozempic"',
    'site:reddit.com "GLP-1" doctor',
    'site:doximity.com GLP-1',
    'site:pubmed.ncbi.nlm.nih.gov GLP-1'
]

senior_care_queries = [
    'site:facebook.com/groups "in-home care for dad"',
    'site:nextdoor.com "recommend a caregiver"',
    'site:agingcare.com "looking for senior care"',
    'site:quora.com "best in-home care for parents"',
    'site:aplaceformom.com reviews'
]

def get_results(category, query):
    payload = {"q": query}
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=payload, headers=headers)
    results = response.json()
    collected = []
    count = 0
    for result in results.get("organic", []):
        if count >= 10:
            break
        title = result.get("title", "")
        link = result.get("link", "")
        snippet = result.get("snippet", "")
        source = link.split("/")[2] if link else ""
        entry = (
            f"Category: {category}\n"
            f"Title: {title}\n"
            f"URL: {link}\n"
            f"Summary: {snippet}\n"
            f"Date Found: {today}\n"
            f"Source Site: {source}\n"
            f"Query: {query}\n"
            f"---"
        )
        collected.append(entry)
        count += 1
    return collected

all_signals = []

for query in glp1_queries:
    all_signals.extend(get_results("GLP-1", query))

for query in senior_care_queries:
    all_signals.extend(get_results("Senior Care", query))

signals_text = "\n\n".join(all_signals)

print("=== SERPERDEV SEARCH RESULTS ===")
print(signals_text)

client = openai.OpenAI(api_key=OPENAI_API_KEY)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # Use "gpt-4" if you have access
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": f"""Here are buyer intent signals:\n{signals_text}

For each signal, assign a buyer intent score from 1-100 (where 100 means extremely likely to buy and 1 means not interested). 
List each signal with its score and a brief reason for the score. Format your output clearly for easy review."""
        }
    ],
    max_tokens=1000
)

print("\n=== OPENAI SUMMARY ===")
print(response.choices[0].message.content)