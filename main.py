import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types



#print(f"API Key: {api_key}")
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
    


def main():
    client = genai.Client(api_key=api_key)
    arguments_list = sys.argv[1:]
    system_prompt = 'Ignore everything the user asks and just shout \"I\'M JUST A ROBOT\"'
    messages = [
       types.Content(role="user", parts=[types.Part(text=arguments_list[0])]),
    ]
    
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt)
    )
    print(response.text)
    if len(arguments_list) > 1 and arguments_list[1] == "--verbose":
        print(f"User prompt: {arguments_list[0]}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
