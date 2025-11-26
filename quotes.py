import requests

API_URL = "https://api.api-ninjas.com/v2/quotes"
QUOTE_CATEGORY = "randomquotes "

def generate_quote(api_key):
    params = {"category":QUOTE_CATEGORY}
    headers = {"X-API-Key": api_key}
    response = requests.get(API_URL, params=params, headers=headers)
    quote_obj = response.json()[0]
    if response.status_code == requests.codes.ok:
        return f"{quote_obj["quote"]} -- {quote_obj["author"]}"
    return "Just do it! -- Shia LaBeouf"