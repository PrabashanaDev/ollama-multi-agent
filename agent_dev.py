import time
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load the variables from the .env file
load_dotenv()

# Retrieve the IP address securely
laptop_ip = os.getenv("LAPTOP_IP")

# Build the base URL dynamically
client = OpenAI(base_url=f'http://{laptop_ip}:11434/v1', api_key='ollama')

BOARD_FILE = "message_board.txt"
TURN_FILE = "turn.txt"
# ... rest of your code remains exactly the same ...

def read_file(filepath):
    if not os.path.exists(filepath): return ""
    with open(filepath, 'r', encoding='utf-8') as f: return f.read().strip()

def write_to_board(role, message):
    with open(BOARD_FILE, 'a', encoding='utf-8') as f: f.write(f"\n\n--- {role} ---\n{message}")

def set_turn(turn_name):
    with open(TURN_FILE, 'w') as f: f.write(turn_name)

print(" Developer Agent Running in Background...")

while True:
    current_turn = read_file(TURN_FILE)
    
    if current_turn == "DEVELOPER":
        print("\n[Developer's Turn] Reading board and thinking...")
        history = read_file(BOARD_FILE)
        
        prompt = f"You are a backend developer. Read the conversation and write the requested code. Do not explain the code, just write it.\n\nHistory:\n{history}"
        
        try:
            response = client.chat.completions.create(
                model="qwen2.5-coder:1.5b",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )
            reply = response.choices[0].message.content
            print("Done! Passing baton to Security.")
            
            write_to_board("DEVELOPER", reply)
            set_turn("SECURITY") # Pass the baton
            
        except Exception as e:
            print(f"Error connecting to laptop: {e}")
            time.sleep(5)
            
    # If it's not our turn, sleep for 3 seconds so we don't fry the CPU
    time.sleep(3)