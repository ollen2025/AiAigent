import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from system_prompt import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Could not find API key, please provide the .env file with the key")

client = genai.Client(api_key=api_key)

#user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

parser = argparse.ArgumentParser(description="Gemini Chatbot")
parser.add_argument("user_prompt", type=str, help= "User prompt")
parser.add_argument("--verbose", action="store_true", help= "Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, 
                                        temperature=0,
                                        tools=[available_functions]
                                        )   
    )

    if response.usage_metadata is None:
        raise RuntimeError("Usage_metadata i empty")

    if response.candidates:
        for rc in response.candidates: 
            messages.append(rc.content)
    
    promt_token = response.usage_metadata.prompt_token_count
    response_token = response.usage_metadata.candidates_token_count
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {promt_token}")
        print(f"Response tokens: {response_token}")
    
    if response.function_calls:
        function_response = []
        for f in response.function_calls:
            print(f"Calling function: {f.name}({f.args})")
            function_call_result = call_function(f, args.verbose)
            if not function_call_result.parts:
                raise RuntimeError("Function call result is empty")
            if not function_call_result.parts[0].function_response:
                raise RuntimeError("Function call result content is empty")
            if not function_call_result.parts[0].function_response.response:
                raise RuntimeError("Function call result response is empty")
            parts = function_call_result.parts[0]
            function_response.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="tool", parts=function_response))
    else:
        print("Response:")
        print(response.text)
        break
    
else:
    print("Reached maximum number of iterations (20), stopping.")
    exit(1)
