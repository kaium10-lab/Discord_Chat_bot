from google import genai

client = genai.Client(api_key="AIzaSyApMwudiqyg0NcFrWYIWl9Nt3yxp1R3KkY")

models = client.models.list()
for m in models:
    print(m.name)
