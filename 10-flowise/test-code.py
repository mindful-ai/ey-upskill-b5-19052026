import requests

API_URL = "https://cloud.flowiseai.com/api/v1/prediction/96a98eb3-aed8-4d40-830b-38f91939a66a"

def query(payload):
    response = requests.post(API_URL, json=payload)
    return response.json()
    
output = query({
    "question": "Hey, how are you?",
})

print(output["text"])