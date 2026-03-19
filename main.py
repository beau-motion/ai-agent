import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
import prompts
import call_function


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt
    verbose = args.verbose

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("api key not found")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    client = genai.Client(api_key=api_key)
    generate_content(user_prompt, client, messages, verbose)


def generate_content(user_prompt, client, messages, verbose):
    system_prompt = prompts.system_prompt
    available_functions = call_function.available_functions
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt, temperature=0
        ),
    )
    metadata = response.usage_metadata
    if metadata is None:
        raise RuntimeError("Cannot retrieve token metadata")

    prompt_tokens = metadata.prompt_token_count
    response_tokens = metadata.candidates_token_count

    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    print("Response: ")
    print(response.text)


if __name__ == "__main__":
    main()
