import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import *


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
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt, temperature=0
            ),
        )

        if not response.usage_metadata:
            raise RuntimeError("Cannot retrieve token metadata")


        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        if verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")

        if not response.function_calls:
            print("Response: ")
            print(response.text)
            return
        
        function_call_result = call_function(response.function_calls[0])

        if not function_call_result.parts:
            raise Exception("Function returned no response")
        if not function_call_result.parts[0].function_response:
            raise Exception("No function result found")
        if not function_call_result.parts[0].function_response.response:
            raise Exception("No result content")
        
        function_results = []
        function_results.append(function_call_result.parts[0])
        messages.append(types.Content(role="user", parts=function_results))
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
    
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
    
    exit(1)


if __name__ == "__main__":
    main()
