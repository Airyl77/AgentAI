import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
google_api_key = os.environ.get("GEMINI_API_KEY")


def main():
    print("Hello from agentai!")
    
    client = genai.Client(api_key=google_api_key)

    # Attempt a simple content generation

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    )

    # If the call succeeds without an exception

    print(f"Response: {response.text}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}") 


if __name__ == "__main__":
    main()
