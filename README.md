# Local Autonomous Multi-Agent AI System

## Overview
A lightweight, completely local, and air-gapped multi-agent orchestration framework. This project utilizes Python and the Ollama API to run an autonomous "Baton Pass" loop between two AI agents (a Backend Developer and a Cybersecurity Expert). 

By utilizing a shared file-based state architecture rather than complex, memory-heavy frameworks, this system is optimized to run smaller language models (like `qwen2.5-coder:1.5b`) efficiently on low-resource hardware over a local network bridge.

## Architecture

The system avoids the overhead of traditional orchestration frameworks (e.g., CrewAI, AutoGen) by utilizing a file-based shared memory and turn-taking protocol:
* **Shared State (`message_board.txt`):** Acts as the central context window. Agents read the history, append their generated code or critique, and step back.
* **The Baton Pass (`turn.txt`):** A synchronization mechanism. Agents run in continuous background loops, sleeping until their specific role (e.g., `DEVELOPER` or `SECURITY`) is written to this file. Upon completing their task, they overwrite the file with the opposing agent's role, passing control seamlessly.
* **Network Bridge:** The Python scripts run on a host machine, querying an Ollama server running on a secondary machine via local IPv4, allowing distributed processing.

## Prerequisites

To run this project, you will need:
* **Python 3.8+** installed on the host machine.
* **Ollama** installed on the processing machine.
* A local language model pulled via Ollama (default: `qwen2.5-coder:1.5b`).

## Installation and Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
```

### 2. Install Dependencies
The project relies on the official OpenAI Python client (compatible with Ollama) and `python-dotenv` for secure environment variable management.
```bash
pip install openai python-dotenv
```

### 3. Configure the Environment
Create a `.env` file in the root directory. Add the local IPv4 address of the machine running the Ollama server.
```env
LAPTOP_IP=192.168.1.xxx
```

### 4. Configure the Ollama Server
By default, Ollama only listens to `localhost`. To allow the host machine to send requests over the local network, you must expose the Ollama server. On the machine running Ollama, open a command prompt and run:
```cmd
set OLLAMA_HOST=0.0.0.0
ollama serve
```
*(Note: Ensure your firewall allows inbound TCP connections on port 11434).*

## Usage

### Starting a Task
1. Open `message_board.txt` and clear any previous content.
2. Write your initial prompt at the top of the file (e.g., "Write a secure PHP Laravel authentication controller.").
3. Save and close the file.

### Starting the Engine
1. Open `turn.txt`.
2. Clear the file, type the word `DEVELOPER`, and save it.
3. Double-click the `Start_Agents.bat` file.

This batch script will automatically spawn two isolated terminal instances. The Developer agent will read the prompt, generate the code, write it to the message board, and pass the baton to the Security agent, initiating the autonomous loop.

### Halting the Loop
To pause the agents, open `turn.txt` and change the text to `PAUSED`. Both Python scripts will enter an idle sleep state until a valid role is restored. To terminate the session, close the terminal windows.

## Project Structure

```text
├── .env                  # Local IP configuration (ignored in Git)
├── .gitignore            # Git ignore rules
├── LoginController.php   # Sample target file for the standalone auditor
├── Start_Agents.bat      # Master execution script for Windows
├── agent_dev.py          # Script for the Developer Agent logic
├── agent_sec.py          # Script for the Security Expert Agent logic
├── file_fixer.py         # Standalone utility to auto-fix individual code files
├── message_board.txt     # Shared memory and output interface
├── turn.txt              # Execution state management
└── README.md             # Project documentation
```

## Security Notice
This project is intended for local network deployment. Do not expose your Ollama server port (11434) to the public internet without implementing proper reverse proxy authentication.

## License
Distributed under the MIT License.