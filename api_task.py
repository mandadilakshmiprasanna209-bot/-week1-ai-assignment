import urllib.request
import json

print("Fetching data from API...\n")

try:
    url = "https://catfact.ninja/fact"

    # Create request with User-Agent
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response = urllib.request.urlopen(req)

    data = json.loads(response.read())

    print("===== RANDOM CAT FACT =====")
    print(data["fact"])

    with open("api_output.txt", "a") as file:
        file.write(data["fact"] + "\n")

    print("\nFact saved to api_output.txt")

except Exception as e:
    print("Error:", e)