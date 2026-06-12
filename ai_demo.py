from ollama import chat

question = input("Ask Aerospace AI: ")

response = chat(
    model='qwen2.5:0.5b',
    messages=[
        {
            'role': 'user',
            'content': question
        }
    ]
)

print("\nResponse:\n")
print(response['message']['content'])
