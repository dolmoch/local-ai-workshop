#!/bin/bash

model=qwen3
#model=qwen3:30b-a3b-q4_K_M

file="$1"
if [[ "$file" == "" ]]; then
  echo "Usage: $0 <image file>"
fi

{
  echo "please read this poor OCR scan and summarize the page"
  tesseract "$file" stdout
} | ollama run --think=false "$model"
