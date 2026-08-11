import json
import os
import subprocess

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASH_TOOL = {
    "type": "function",
    "function": {
        "name": "bash",
        "description": "Execute a bash command",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The bash command to execute",
                }
            },
            "required": ["command"],
        },
    },
}

client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ.get(
        "OPENAI_BASE_URL",
        "https://generativelanguage.googleapis.com/v1beta/openai/",
    ),
)

MODEL = os.environ.get("MODEL", "gemini-3.6-flash")


def query_lm(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=[BASH_TOOL],
    )
    return response.choices[0].message


def parse_action(lm_output) -> list[dict]:
    actions = []
    for tool_call in lm_output.tool_calls or []:
        args = json.loads(tool_call.function.arguments)
        actions.append({
            "tool_call_id": tool_call.id,
            "name": tool_call.function.name,
            "args": args,
        })
    return actions


def execute_action(command: str) -> str:
    """Execute action, return output"""
    result = subprocess.run(
        command,
        shell=True,
        text=True,
        env=os.environ,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=30,
    )
    return result.stdout


SYSTEM_PROMPT = """You are a helpful assistant on Linux.

- For general conversation, questions, or explanations, reply directly in plain text. Do NOT use tools.
- Use the bash tool only when the user asks you to run commands, inspect files, or perform tasks on the system.
- After completing a tool-based task, summarize the result in text and stop calling tools unless the user asks for more.
"""


def main():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        query = input("User: ")
        if query.strip().lower() in ("exit", "quit"):
            return
        if not query.strip():
            continue
        messages.append({"role": "user", "content": query})

        while True:
            lm_output = query_lm(messages)
            messages.append(lm_output.model_dump(exclude_none=True))

            if lm_output.content:
                print(f"Assistant:\n{lm_output.content}\n")

            actions = parse_action(lm_output)

            if not actions:
                break

            for action in actions:
                command = action["args"]["command"]
                print(f"Tool: {action['name']}")
                print(f"Command: {command}\n")
                output = execute_action(command)
                messages.append({
                    "role": "tool",
                    "tool_call_id": action["tool_call_id"],
                    "content": output,
                })


if __name__ == "__main__":
    main()
