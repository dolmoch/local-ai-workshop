#!/bin/bash

model="qwen3"
#model="qwen3:30b-a3b-q4_K_M"
print_prompts=false

side=left
context_left=""
context_right=""
columns=`tput cols`
((width=columns*3/4))
color_normal="`tput sgr0`"
color_left="`tput setaf 11`"
color_right="`tput setaf 13`"


function set_topic {
  if [[ "$1" == "" ]]; then
    topic="how easy it is to work with local LLMs"
  else
    topic="$1"
  fi
  output="Hello. Let's talk about $topic."
  system_left="You want to talk about $topic. Be brief."
  system_right="You are very curious about what the other has to say. Be brief."
}


function print_output {
  echo
  if [[ $side == left ]]; then
    ((gap=0))
    color="$color_left"
  else
    ((gap=columns-width))
    color="$color_right"
  fi
  echo "$output" | fold -s -w $width | while read line; do
    printf "%-${gap}s%s\n" "" "$color$line$color_normal"
  done
}


function set_prompt {
  if [[ $side == left ]]; then
    context_left="$context_left<user>$output</user>"
    prompt="<system>$system_left</system>$context_left"
  else
    context_right="$context_right<user>$output</user>"
    prompt="<system>$system_right</system>$context_right"
  fi
}


function ask_llm {
  if [[ $print_prompts == true ]]; then
    echo "$prompt"
  fi
  output=`echo "$prompt" | ollama run --think=false $model`
}


function process_output_and_switch_sides {
  if [[ $side == left ]]; then
    side=right
    context_left="$context_left<assistant>$output</assistant>"
  else
    side=left
    context_right="$context_right<assistant>$output</assistant>"
  fi
}


set_topic "$1"
while :; do
  print_output
  set_prompt
  ask_llm
  process_output_and_switch_sides
done
