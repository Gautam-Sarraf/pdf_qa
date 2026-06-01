import sys
import os
from openai import OpenAI
from dotenv import load_dotenv
from util import extract_text, build_system_prompt

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MAX_CHARS = 15000

def main():
    # STEP 1: Get the PDF filepath from command line arguments
    # hint: sys.argv[1] is the first argument after "python main.py"
    # if no argument given, print "Usage: python main.py <path_to_pdf>" and exit

    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_pdf>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    if not os.path.exists(pdf_path):
        print(f"Error: File not found at {pdf_path}")
        sys.exit(1)

    # STEP 2: Extract text from the PDF using your utils function
    # print: "PDF loaded: {filename} ({len(text)} characters)"
    # hint: os.path.basename(filepath) gives you just the filename

    filename = os.path.basename(pdf_path)
    text = extract_text(pdf_path)
    print(f"PDF loaded: {filename} ({len(text)} characters)")

    if len(text) > MAX_CHARS:
        print(f"Warning: PDF is large ({len(text)} chars). Trimming to {MAX_CHARS}.")
        text = text[:MAX_CHARS]

    # STEP 3: Build the system prompt using your utils function
    system_prompt = build_system_prompt(text)

    # STEP 4: Start messages list with the system prompt
    # then run the exact same chat loop as Project 1
    # - input("You: ")
    # - skip empty input
    # - exit on "exit"
    # - append user message, call API, print reply, append assistant reply
    # no need to save history this time


    messages = [{"role": "system", "content": system_prompt}]
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break
        if not user_input:
            continue
        
        messages.append({"role": "user", "content": user_input})
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        
        assistant_response = response.choices[0].message.content
        print("AI:", assistant_response)
        print("Token Usage: ", response.usage.total_tokens)
        messages.append({"role": "assistant", "content": assistant_response})

if __name__ == "__main__":
    main()