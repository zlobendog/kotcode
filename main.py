import os  
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types


def get_usage_stats(response):
    if response.usage_metadata:
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        return prompt_tokens, response_tokens
    
    raise RuntimeError("Usage metadata not found in response")

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    # Getting arguments
    parser = argparse.ArgumentParser(description="KotCode")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Seding prompt to the model
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages  
        )


    prompt_tokens, response_tokens = get_usage_stats(response)
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
