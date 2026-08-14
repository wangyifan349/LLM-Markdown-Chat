from datetime import datetime
from openai import OpenAI
# Select provider: deepseek / kimi / qwen / openai
PROVIDER = "deepseek"
# Provider configuration
PROVIDERS = {
    "deepseek": {
        "api_key": "YOUR_DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com",
        "model_id": "deepseek-v4-pro",
        "display_name": "DeepSeek"
    },
    "kimi": {
        "api_key": "YOUR_KIMI_API_KEY",
        "base_url": "https://api.moonshot.cn/v1",
        "model_id": "kimi-k3",
        "display_name": "Kimi"
    },
    "qwen": {
        "api_key": "YOUR_QWEN_API_KEY",
        "base_url": "https://YOUR_WORKSPACE_ID.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
        "model_id": "qwen3.8-max",
        "display_name": "Qwen"
    },
    "openai": {
        "api_key": "YOUR_OPENAI_API_KEY",
        "base_url": "https://api.openai.com/v1",
        "model_id": "gpt-5.6",
        "display_name": "OpenAI"
    }
}
# Load selected provider
provider_config = PROVIDERS[PROVIDER]
provider_name = provider_config["display_name"]
# Create API client
client = OpenAI(
    api_key=provider_config["api_key"],
    base_url=provider_config["base_url"]
)
# Conversation context
chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."}
]
# Create a separate Markdown file for each session
log_file = f"{PROVIDER}_{datetime.now():%Y%m%d_%H%M%S}.md"
with open(log_file, "w", encoding="utf-8") as markdown_file:
    markdown_file.write(
        f"# {provider_name} Chat\n\n"
        f"Started: {datetime.now():%Y-%m-%d %H:%M:%S}\n"
    )
print(f"🤖 {provider_name} started")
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
            model=provider_config["model_id"],
            messages=chat_messages
        )
        assistant_reply = response.choices[0].message.content
        print(f"\n{provider_name}: {assistant_reply}")
        # Save assistant reply to context
        chat_messages.append(
            {"role": "assistant", "content": assistant_reply}
        )
        # Append this round to Markdown
        with open(log_file, "a", encoding="utf-8") as markdown_file:
            markdown_file.write(
                f"\n## 👤 User\n{user_input}\n"
                f"\n## 🤖 {provider_name}\n{assistant_reply}\n"
            )
    except Exception as error:
        # Remove failed user message from context
        chat_messages.pop()
        print(f"❌ Request failed: {error}")
