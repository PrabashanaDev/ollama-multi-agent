import os
import re
from openai import OpenAI

# 1. Connect to the old laptop (Put your actual laptop IP here)
client = OpenAI(base_url='http://192.168.10.2:11434/v1', api_key='ollama')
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

Open your `LoginController.php` file immediately after it finishes to see how the model modified the file!