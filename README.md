# \# WhatsApp MCP Server

# 

# A local WhatsApp Desktop automation server built with Python and the Model Context Protocol (MCP), designed to connect AI agents powered by locally hosted Large Language Models (LLMs) to WhatsApp.

# 

# By exposing WhatsApp messaging as an MCP tool, the project allows an MCP-compatible AI client to discover and invoke messaging functionality. When paired with a locally hosted model through a client such as Qwen Code and Ollama, this provides the foundation for an agentic messaging workflow.

# 

# Rather than manually calling Python functions, users can interact with an AI agent that can interpret messaging requests and use the available MCP tools.

# 

# \## Local AI Agent Integration

# 

# The project is designed to work with locally hosted LLMs through an MCP-compatible client.

# 

# Example technology stack:

# 

# \- \*\*Ollama:\*\* Runs LLMs locally.

# \- \*\*Qwen:\*\* Provides the language model for interpreting user instructions.

# \- \*\*Qwen Code:\*\* Acts as the MCP host/client.

# \- \*\*WhatsApp MCP Server:\*\* Exposes WhatsApp messaging functionality as an MCP tool.

# \- \*\*WhatsApp Desktop:\*\* Executes the actual messaging operation.

# 

# \### Intended Workflow

# 

# 1\. The user gives an instruction to the AI agent.

# 2\. The locally hosted LLM interprets the request.

# 3\. The MCP client makes the available WhatsApp tool accessible to the agent.

# 4\. The agent can invoke the `send\_message` tool with the recipient and message.

# 5\. The WhatsApp controller opens the conversation and drafts the message.

# 6\. A Tkinter confirmation dialog asks the user for approval.

# 7\. Upon confirmation, the message is sent through WhatsApp Desktop.

# 

# This architecture allows locally hosted AI models to interact with desktop applications through MCP without requiring a cloud-hosted LLM.

# 

# \*\*Development status:\*\* MCP server connection and tool discovery have been verified. However, reliable end-to-end AI-driven tool invocation has not yet been validated.

# \## Features

# 

# \- Launches or detects WhatsApp Desktop.

# \- Searches for WhatsApp contacts.

# \- Opens the selected conversation.

# \- Drafts messages in the chat composer.

# \- Requests user confirmation through a Tkinter dialog before sending.

# \- Clears the drafted message if sending is cancelled.

# \- Exposes message-sending functionality as an MCP tool.

# \- Supports standalone execution through a command-line interface.

# 

# \## Architecture

# 

# The project is organized into three main layers.

# 

# \### 1. WhatsApp Automation Layer

# 

# Located in `whatsapp/`.

# 

# \- `window.py`: Detects, launches, and interacts with the WhatsApp Desktop window.

# \- `contacts.py`: Searches for contacts and opens conversations.

# \- `messages.py`: Drafts messages and handles confirmation and sending.

# 

# \### 2. Application Layer

# 

# `main.py` provides a command-line interface for standalone execution.

# 

# \### 3. MCP Layer

# 

# Located in `mcp\_server/`.

# 

# `server.py` initializes the MCP server and exposes the `send\_message` tool, which invokes the WhatsApp automation layer.

# 

# \## Project Structure

# 

# ```text

# WhatsApp-MCP/

# │

# ├── main.py

# ├── config.py

# ├── requirements.txt

# ├── LICENSE

# ├── README.md

# ├── .gitignore

# │

# ├── whatsapp/

# │   ├── \_\_init\_\_.py

# │   ├── window.py

# │   ├── contacts.py

# │   └── messages.py

# │

# └── mcp\_server/

# &#x20;   ├── \_\_init\_\_.py

# &#x20;   └── server.py

# ```

# 

# \## Requirements

# 

# \- Windows 10 or later

# \- Python 3.13

# \- WhatsApp Desktop

# \- An MCP-compatible client for MCP integration

# 

# \## Installation

# 

# Clone the repository:

# 

# ```bash

# git clone <repository-url>

# cd WhatsApp-MCP

# ```

# 

# Install dependencies:

# 

# ```bash

# python -m pip install -r requirements.txt

# ```

# 

# Make sure WhatsApp Desktop is installed and you are logged in.

# 

# \## Standalone Usage

# 

# Run the application using:

# 

# ```powershell

# python main.py "Contact Name" "Your message here"

# ```

# 

# A Tkinter confirmation dialog will appear before the message is sent.

# 

# \- Selecting \*\*Yes\*\* executes the send action.

# \- Selecting \*\*No\*\* cancels sending and clears the draft.

# 

# \## MCP Integration

# 

# The project exposes the following MCP tool:

# 

# \### `send\_message`

# 

# \*\*Parameters:\*\*

# 

# | Parameter | Type | Description |

# |---|---|---|

# | `contact` | string | WhatsApp contact name |

# | `message` | string | Message to send |

# 

# The MCP server uses STDIO transport.

# 

# The server can be launched with:

# 

# ```powershell

# python mcp\_server/server.py

# ```

# 

# An MCP-compatible client can register the server as a local MCP server and discover its `send\_message` tool.

# 

# The Python controller currently handles confirmation through its own Tkinter dialog. This is separate from any approval mechanism provided by an MCP client.

# 

# \## Limitations

# 

# \- Designed specifically for WhatsApp Desktop on Windows.

# \- Relies on Windows UI Automation and mouse/keyboard interaction.

# \- Changes to WhatsApp Desktop's interface may affect automation.

# \- Contact matching uses partial name matching and may select an unintended result when multiple contacts have similar names.

# \- WhatsApp must be installed and logged in.

# \- The application depends on the desktop session being available and interactive.

# 

# \## Development Notes

# 

# The MCP server was successfully started and connected to an MCP client, and its tool was discovered.

# 

# End-to-end AI-driven tool invocation has not yet been reliably validated.

# 

# \## License

# 

# This project is licensed under the MIT License. See the `LICENSE` file for details.

