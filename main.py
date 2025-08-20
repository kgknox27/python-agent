import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import Client, types
from google.genai.types import Candidate, Content, GenerateContentResponse, Part

from config import SYSTEM_PROMPT
from functions.call_function import call_function
from tools import available_functions

_ = load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():
    print("Hello from python-agent!")

    args = sys.argv[1:]
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    verbose = "--verbose" in sys.argv
    prompt = args[0]
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    try:
        final_response: str = generate_content(client, messages, verbose, 1)
        print(final_response)
    except Exception as e:
        raise Exception(f"Exception occured int he generate conect loop... {e}")


def generate_content(
    client: Client, messages: list[Content], verbose: bool, count: int
) -> str:
    if count > 20:
        return "Exceeded limit on iterations"

    new_messages: list[Content] = messages

    response: GenerateContentResponse | None = client.models.generate_content(  # pyright: ignore[reportUnknownMemberType]
        model="gemini-2.0-flash-001",
        contents=new_messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=SYSTEM_PROMPT
        ),
    )

    text = response.text
    prompt_tokens = response.usage_metadata.prompt_token_count  # pyright: ignore[reportOptionalMemberAccess]
    response_tokens = response.usage_metadata.candidates_token_count  # pyright: ignore[reportOptionalMemberAccess]
    function_calls = response.function_calls
    function_responses: list[Part] = []
    candidates: list[Candidate] | None = response.candidates

    if candidates:
        for candidate in candidates:
            if candidate.content:
                new_messages.append(candidate.content)

    if verbose:
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")

    if not function_calls:
        return f"Final Response: {text}"

    for function_call_part in function_calls:
        func_response: Content = call_function(function_call_part, verbose)

        if not func_response.parts or not func_response.parts[0].function_response:
            raise Exception("No response from function")

        if verbose:
            print(f"-> {func_response.parts[0].function_response.response}")

        new_messages.append(types.Content(role="user", parts=[func_response.parts[0]]))
        function_responses.append(func_response.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    return generate_content(client, new_messages, verbose, count + 1)


if __name__ == "__main__":
    main()
