import requests

response = requests.get("https://coinmarketcap.com/")
# print(response.text)
response_parse = response.text.split("<span>")
for parse_elem in response_parse:
    if parse_elem.startswith("$"):
        print(parse_elem)