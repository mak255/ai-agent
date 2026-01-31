import os
from dotenv import load_dotenv
import argparse
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Gemini API Key is not set in env")

    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)],
        )
    ]
    for _ in range(20):
        generate_content(client, messages, args)
    print("Max iterations reached")
    exit(-1)


def generate_content(
    client: genai.Client, messages: list[types.Content], args: argparse.Namespace
):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt, temperature=0
        ),
    )
    if response.usage_metadata is None:
        raise RuntimeError("Usage metadata is None")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.function_calls:
        function_result = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            if len(function_call_result.parts) == 0:
                raise Exception("Function call result has no parts")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function call result has no function response")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function call result has no response")
            function_result.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(
            types.Content(
                role="user",
                parts=function_result,
            )
        )
    else:
        print(response.text)
        exit(0)


if __name__ == "__main__":
    main()
