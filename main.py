import os  
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.call_function import *
import sys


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
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        # Seding prompt to the model
        response = client.models.generate_content(
            model='gemini-2.5-pro', 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0),
            )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        prompt_tokens, response_tokens = get_usage_stats(response)
        if response.function_calls:
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception("Should've been parts in that function call results")
                if not function_call_result.parts[0].function_response:
                    raise Exception("Function response is None")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Function produced no results")
                function_results.append(function_call_result.parts[0])
                messages.append(types.Content(role="user", parts=[function_call_result.parts[0]]))

        else:
            break
    if not response.text:
        sys.exit("Model did not return an answer in 20 iterations")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    
    else:
        print("Response:")
        print(response.text)

if __name__ == "__main__":
    main()
