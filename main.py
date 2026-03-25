import os
from dotenv import load_dotenv
from google import genai
from langsmith import Client

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
langsmith_api_key = os.getenv("LANGSMITH_API_KEY")


client = genai.Client()
langsmith_client = Client()


def main():
    print(google_api_key)
    print(langsmith_api_key)

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents="Explain how AI works in a few words",
    )

    print(response.text)


if __name__ == "__main__":
    main()
