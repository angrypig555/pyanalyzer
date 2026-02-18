from ollama import chat
from ollama import ChatResponse
import os
import sys

hexdump = os.system("hexdump" + sys.argv[1])
chatinput = "Please analyse this hexdump of an image file and find any irregularities like hidden messages" + hexdump

response: ChatResponse = chat(model='gemma3', messages=[
	{
	 'role': 'user',
	 'content':
	}

]

print(response.message.content)
