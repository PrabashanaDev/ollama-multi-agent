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
    with open(filepath, 'r') as f: return f.read().strip()

def write_to_board(role, message):
    with open(BOARD_FILE, 'a') as f: f.write(f"\n\n--- {role} ---\n{message}")

def set_turn(turn_name):
    with open(TURN_FILE, 'w') as f: f.write(turn_name)

print(" Security Agent Running in Background...")

while True:
    current_turn = read_file(TURN_FILE)
    
    if current_turn == "SECURITY":
        print("\n[Security's Turn] Analyzing the developer's code...")
        history = read_file(BOARD_FILE)
        
        prompt = f"You are a Security Expert. Review the developer's code. If there are vulnerabilities, explain them and provide the fixed code. If the code is completely secure and has no issues, you MUST ONLY output the word 'APPROVED' and nothing else.\n\nHistory:\n{history}"
        
        try:
            response = client.chat.completions.create(
                model="qwen2.5-coder:1.5b",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            reply = response.choices[0].message.content
            
            # --- ADD THE EXIT CHECK HERE ---
            if "APPROVED" in reply:
                print("✅ Code is secure! Halting the loop.")
                write_to_board("SECURITY EXPERT", "✅ APPROVED. The code is completely secure.")
                set_turn("PAUSED") # Changes turn.txt to PAUSED so both agents go to sleep
                continue # Skips the rest of the code below and goes back to sleeping
            # -------------------------------

            print("Done! Passing baton back to Developer.")
            
            write_to_board("SECURITY EXPERT", reply)
            set_turn("DEVELOPER") # Pass the baton back
            
        except Exception as e:
            print(f"Error connecting to laptop: {e}")
            time.sleep(5)
            
    # Sleep for 3 seconds while waiting for our turn
    time.sleep(3)