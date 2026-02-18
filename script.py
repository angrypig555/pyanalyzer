from ollama import chat
from ollama import ChatResponse
import os
import sys
import subprocess

hexdump = "hexdump" + " " + sys.argv[1]
result = subprocess.check_output(hexdump, shell=True, text=True)
chatinput = "Please analyse this hexdump of an image file and find any irregularities like hidden messages" + result

response: ChatResponse = chat(model='gemma3:4b', messages=[
  {'role': 'system', 'content': 'You are a an AI agent created to find any irregularities like secret messages in the hex dump of a PNG image. Find all and any irregularities or hidden messages.'},
  {
    'role': 'user',
    'content': chatinput,
  },
])

print(response.message.content)
