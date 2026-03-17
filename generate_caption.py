import sys
from ollama import chat
 
if len(sys.argv) != 2:
    print("Usage: python ollama-vision-cli.py <path_to_image>")
    sys.exit(1)
 
path = sys.argv[1]
 
response = chat(
    model='gemma3',
    messages=[
        {
            'role': 'user',
            'content': 'What is in this image? Be concise.',
            'images': [path],
        }
    ],
)
 
print(response.message.content)