from datetime import datetime
from openai import OpenAI
# DeepSeek API configuration
API_KEY = "YOUR_DEEPSEEK_API_KEY"
BASE_URL = "https://api.deepseek.com"
MODEL_ID = "deepseek-v4-pro"
# Create API client
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
# Conversation context
chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."}
]
# Create a new Markdown file for each program launch
log_file = f"deepseek_{datetime.now():%Y%m%d_%H%M%S}.md"
with open(log_file, "w", encoding="utf-8") as markdown_file:
    markdown_file.write(
        f"# DeepSeek Chat\n\nStarted: {datetime.now():%Y-%m-%d %H:%M:%S}\n"
    )
print("🤖 DeepSeek started")
print(f"📝 Log file: {log_file}")
print("Type exit, quit, or 退出 to stop.")
while True:
    user_input = input("\nYou: ").strip()
    # Exit commands
    if user_input.lower() in {"exit", "quit", "退出"}:
        break
    if not user_input:
        continue
    # Add user message to context
    chat_messages.append({"role": "user", "content": user_input})
    try:
        # Send the complete conversation history
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=chat_messages
        )
        assistant_reply = response.choices[0].message.content
        print(f"\nDeepSeek: {assistant_reply}")
        # Save assistant reply to context
        chat_messages.append(
            {"role": "assistant", "content": assistant_reply}
        )
        # Append this round to Markdown
        with open(log_file, "a", encoding="utf-8") as markdown_file:
            markdown_file.write(
                f"\n## 👤 User\n{user_input}\n"
                f"\n## 🤖 DeepSeek\n{assistant_reply}\n"
            )
    except Exception as error:
        # Remove failed user message from context
        chat_messages.pop()
        print(f"❌ Request failed: {error}")
