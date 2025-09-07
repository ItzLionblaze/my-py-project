import requests
import openai

SERPER_API_KEY = "5e9a2412482d7841c219445db6a17ab832daa458"
OPENAI_API_KEY = " [REMOVED-SECRET]"

url = "https://google.serper.dev/search"
query = 'site:linkedin.com/in OR site:reddit.com "GLP-1" OR "Ozempic" MD OR NP'
payload = { "q": query }
headers = {
    "X-API-KEY": SERPER_API_KEY,
    "Content-Type": "application/json"
}
response = requests.post(url, json=payload, headers=headers)
results = response.json()
print ("---- Result ---")
print (results)
organic_results = results.get("organic", [])
linkedin_result = organic_results[0] 
reddit_result = organic_results[6]    
print("---- LinkedIn Result ----")
print("Name/Title:", linkedin_result.get("title"))
print("Subtitle:", linkedin_result.get("subtitle")) 
print("Link:", linkedin_result.get("link"))
print("Bio:", linkedin_result.get("snippet"))
print("---- Reddit Result ----")
print("Name/Title:", reddit_result.get("title"))
print("Subtitle:", reddit_result.get("subtitle")) 
print("Link:", reddit_result.get("link"))
print("Bio:", reddit_result.get("snippet"))

client = openai.OpenAI(api_key=OPENAI_API_KEY)
response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # Use "gpt-4" if you have access
    messages=[
        {"role": "system", "content": "You are a nyne.ai manager."},
        {"role": "user", "content": f"""Here are buyer intent signals:\n{organic_results}

Only for the signal in index 0 and 6 in the list, assign a buyer intent score from 1-100 (where 100 means extremely likely to buy and 1 means not interested). 
List both signal with its score and a brief reason for the score. Format your output clearly for easy review."""
        }
    ],
    max_tokens=1000
)
print("\n=== OPENAI SUMMARY ===")
print(response.choices[0].message.content)