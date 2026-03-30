import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("GEMINI_API_KEY is not set in the environment variables.")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
)

if response.usage_metadata == None:
    raise RuntimeError("Response is missing usage metadata.")

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if response.function_calls != None:
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, verbose=args.verbose)
        response_list = []
        if len(function_call_result.parts) == 0:
            raise Exception("Function call result is missing parts.")
        elif function_call_result.parts[0].function_response == None:
            raise Exception("Function call response is missing")
        elif function_call_result.parts[0].function_response.response == None:
            raise Exception("Function call response is missing result")
        else:
            response_list.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
 

def main():
    print("Hello from agent!")


if __name__ == "__main__":
    main()
