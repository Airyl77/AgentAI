import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
google_api_key = os.environ.get("GEMINI_API_KEY")


def main():
    verbose = False

    try:
        user_prompt= sys.argv[1]
    except IndexError:
        exit(1)
    
    if len(sys.argv) == 3:
        if sys.argv[2] == "--verbose":
            verbose = True
    
    # print("Hello from agentai!")
    if verbose:
        print(f"User prompt: {user_prompt}")

    client = genai.Client(api_key=google_api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)]),]

    # Attempt a simple content generation

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=messages
    )

    # If the call succeeds without an exception

    print(f"Response: {response.text}")
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}") # type: ignore
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}") # type: ignore


if __name__ == "__main__":
    main()
