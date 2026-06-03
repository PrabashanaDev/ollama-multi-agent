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
RULES_FILE = "knowledge_base/security_rules.txt"


def read_file(filepath):
    if not os.path.exists(filepath): return ""
    with open(filepath, 'r', encoding='utf-8') as f: return f.read().strip()

def write_to_board(role, message):
    with open(BOARD_FILE, 'a', encoding='utf-8') as f: f.write(f"\n\n--- {role} ---\n{message}")

def set_turn(turn_name):
    with open(TURN_FILE, 'w') as f: f.write(turn_name)

print(" Security Agent Running in Background...")

while True:
    current_turn = read_file(TURN_FILE)
    
    if current_turn == "SECURITY":
        print("\n[Security's Turn] Analyzing the developer's code...")
        history = read_file(BOARD_FILE)
        
        # Read the knowledge base file
        security_rules = read_file(RULES_FILE)
        
        # Inject the rules into the AI's brain
        prompt = f"""You are a strict Security Expert. Review the developer's code against the CRITICAL SECURITY KNOWLEDGE BASE.
        
        {security_rules}

        History:
        {history}
        
        INSTRUCTIONS:
        You cannot skip directly to approval. You MUST physically write out a checklist evaluating the code against EVERY rule. 
        
        Format your response EXACTLY like this:
        Rule 1 (SQLi): [Pass or Fail]
        Rule 2 (XSS): [Pass or Fail]
        Rule 3 (IDOR): [Pass or Fail]
        Rule 4 (Hardcoded Secrets): [Pass or Fail]
        Rule 5 (Command Injection): [Pass or Fail]
        Rule 6 (Cryptographic Failures): [Pass or Fail]
        Rule 7 (Input Validation): [Pass or Fail]
        Rule 8 (Rate Limiting): [Pass or Fail]
        Rule 9 (Error Handling): [Pass or Fail]
        
        If ANY rule is marked 'Fail', explain why and provide the fixed code.
        If, and ONLY if, ALL rules are marked 'Pass', write the word 'APPROVED' at the very bottom of your response.
        """
        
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