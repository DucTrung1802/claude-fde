import anthropic

# SDK tự đọc API key từ biến môi trường ANTHROPIC_API_KEY (không ghi key vào code)
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-5-5",  # đổi thành "claude-haiku-5-5" nếu muốn rẻ hơn
    max_tokens=1024,
    messages=[{"role": "user", "content": "say 'hi'"}],
)

# In phần chữ trong câu trả lời (bỏ qua các block khác, ví dụ block "thinking")
for block in message.content:
    if block.type == "text":
        print(block.text)

# In số token đã dùng để theo dõi chi phí
print("---")
print("Input tokens :", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)
