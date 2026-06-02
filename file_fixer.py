import os
import re
from openai import OpenAI
from dotenv import load_dotenv

# Load the variables from the hidden .env file
load_dotenv()
laptop_ip = os.getenv("LAPTOP_IP")

# 1. Connect to the old laptop securely
client = OpenAI(base_url=f'http://{laptop_ip}:11434/v1', api_key='ollama')
MODEL = "qwen2.5-coder:1.5b"

# The file you want the agent to read and fix
TARGET_FILE = "LoginController.php"

def read_file(filepath):
    with open(filepath, 'r') as file:
        return file.read()

def write_file(filepath, content):
    with open(filepath, 'w') as file:
        file.write(content)

def extract_code(ai_response):
    """
    Strips away any conversational text the 1.5B model outputs 
    and extracts just the raw code block so your file stays clean.
    """
    match = re.search(r'
http://googleusercontent.com/immersive_entry_chip/0

3. Once pasted, click the green **Commit changes...** button in the top right to save it to your repository.

### Step 2: Sync your local computer
Because you just updated the file on the GitHub website, your local computer is now one step behind. To pull that clean code down to your VS Code folder, run this in your terminal:

```bash
git pull origin main