import sys,os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re,time
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    generate_content(client, messages, verbose)


def generate_content(client, messages, verbose):
    backoff = 2
    for _ in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ),
            )
        except Exception as e:
            msg = str(e)
            is_429 = getattr(e, "code", None) == 429 or "RESOURCE_EXHAUSTED" in msg or "429" in msg
            if not is_429:
                raise

            # default delay
            delay = backoff

            # try to parse structured retryDelay
            try:
                details = getattr(e, "details", {}) or {}
                err = details.get("error", {})
                for d in err.get("details", []):
                    if d.get("@type", "").endswith("RetryInfo"):
                        rd = d.get("retryDelay")  # e.g., "21s"
                        if isinstance(rd, str) and rd.endswith("s"):
                            delay = max(1, int(rd[:-1]))
                            break
            except Exception:
                pass

            if verbose:
                print(f"Rate limited, sleeping {delay}s...")
            time.sleep(delay)
            backoff = min(backoff * 2, 20)
            continue

         # 1) add model messages
        for c in (response.candidates or []):
            messages.append(c.content)

        # 2) handle tool calls
        function_responses = []
        for fc in (response.function_calls or []):
            result = call_function(fc, verbose)
            for part in (result.parts or []):
                function_responses.append(part)

        # if any tool responses, append as a user message
        if function_responses:
            messages.append(types.Content(role="user", parts=function_responses))
            #continue

        # 3) completion check
        if response.text and not function_responses:
            print(response.text)
            break



            
                
if __name__ == "__main__":
    main()