# Ollama Multi-Chat

A small Python CLI that runs a local LLM through [Ollama](https://ollama.com)
and adds what the Ollama terminal chat doesn't keep: saved history and
multiple named chats.

## Why I built this

LLMs are stateless. The model itself remembers nothing between sessions.
`ollama run` forgets everything when you exit. Memory has to be built in the
application layer: store the messages, then send them back to the model on
every request. This project does exactly that.

## Features

- Persistent history: each chat is saved as a JSON file
- Multiple chats: pick an old chat by number or start a new one by name
- Custom tutor behaviour via an Ollama `Modelfile` (system prompt, temperature, context size)
- Fully local, no API key, no cloud

## Requirements

- Windows, macOS or Linux
- [Ollama](https://ollama.com/download) installed and running
- Python 3.10+
- 8 GB RAM minimum for the 7B model (16 GB recommended)

## Setup

```bash
pip install ollama
ollama pull qwen2.5-coder
ollama create matrix-coder -f Modelfile
python chat.py
```

On Windows, if `pip` is blocked by policy, use `python -m pip install ollama`.

## Usage

1. Make sure the Ollama app is running.
2. Run `python chat.py`.
3. Pick a chat by its number, or type a new name to create one.
4. Type `exit` to quit. The chat is saved automatically in the `chats/` folder.

## How it works

1. On start, the script lists the `.json` files in `chats/`.
2. The chosen file is loaded into a `messages` list (or an empty list for a new chat).
3. Each turn, the full `messages` list is sent to the model via `ollama.chat()`.
4. The reply is appended and the list is written back to the JSON file.

## Customising

Edit `Modelfile` to change the system prompt or parameters, then rebuild:

```bash
ollama create matrix-coder -f Modelfile
```

The model name in `chat.py` must match the name used in `ollama create`.

## Known limitations

- The whole history is re-sent on every request, so long chats get slower.
- Once a chat exceeds the context window (`num_ctx`), the oldest messages are silently dropped by the model.
- A 7B model follows system-prompt rules inconsistently, and its Hindi/Hinglish is weak.
- Chat names are used as file names, so characters like `\ / : * ? " < > |` will break the script.
- Chats cannot be switched without exiting and restarting.

## Possible improvements

- Validate chat names
- Trim or summarise old messages
- In-app commands (`/rename`, `/delete`, `/clear`)
- A Telegram or web front end

## License

MIT
