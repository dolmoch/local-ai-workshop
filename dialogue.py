#!/usr/bin/env python3

import json

import click
import requests
from rich.console import Console
from rich.markdown import Markdown
from rich.style import Style

console = Console()

# Constants
model = "qwen3"
# model = "qwen3:30b-a3b-q4_K_M"
print_prompts = False

# Colors
color_normal = ""
color_left = "bright_blue"
color_right = "bright_magenta"

# Initial side
side = "left"

# Context
context_left = []
context_right = []

# System messages
system_left = "You want to talk about $topic. Be brief."
system_right = "You are very curious about what the other has to say. Be brief."

def set_topic(topic):
    if not topic:
        topic = "how easy it is to work with local LLMs"
    output = f"Hello. Let's talk about {topic}."
    system_left = f"You want to talk about {topic}. Be brief."
    system_right = "You are very curious about what the other has to say. Be brief."
    return output, system_left, system_right

def print_output(output, side):
    if side == "left":
        color = color_left
    else:
        color = color_right

    md = Markdown(output, style=Style(color=color))
    console.print(md)

def set_prompt(side, output):
    if side == "left":
        context_left.append({"role": "user", "content": output})
        prompt = [
            {"role": "system", "content": system_left},
            *context_left
        ]
    else:
        context_right.append({"role": "user", "content": output})
        prompt = [
            {"role": "system", "content": system_right},
            *context_right
        ]
    return prompt

def ask_llm(prompt):
    payload = {
        "model": model,
        "messages": prompt,
        "think": False,
        "stream": False
    }
    response = requests.post("http://localhost:11434/api/chat", json=payload)
    response.raise_for_status()
    data = response.json()
    return data.get("message", {}).get("content", "")

def process_output_and_switch_side(output, side):
    if side == "left":
        context_left.append({"role": "assistant", "content": output})
        new_side = "right"
    else:
        context_right.append({"role": "assistant", "content": output})
        new_side = "left"
    return new_side

@click.command()
@click.argument("topic", required=False)
def main(topic):
    global side, context_left, context_right, system_left, system_right

    # Set topic
    output, system_left, system_right = set_topic(topic)

    while True:
        print_output(output, side)
        prompt = set_prompt(side, output)
        if print_prompts:
            console.print("Prompt:", style="bold")
            console.print(json.dumps(prompt, indent=2))
        output = ask_llm(prompt)
        side = process_output_and_switch_side(output, side)

if __name__ == "__main__":
    main()
