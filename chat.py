from datetime import datetime
from openai import OpenAI

PROVIDER = "deepseek"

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

provider_config = PROVIDERS[PROVIDER]

client = OpenAI(
    api_key=provider_config["api_key"],
    base_url=provider_config["base_url"]
)

chat_messages = [
    {
        "role": "system",
        "content": "You are a helpful and accurate assistant."
    }
]

log_file = f"{PROVIDER}_{datetime.now():%Y%m%d_%H%M%S}.md"

with open(log_file, "w", encoding="utf-8") as markdown_file:
    markdown_file.write(
        f"# {provider_config['display_name']} Chat\n\n"
        f"Started: {datetime.now():%Y-%m-%d %H:%M:%S}\n"
    )

print(f"🤖 {provider_config['display_name']} started")
print(f"📝 Log file: {log_file}")
print("Type exit, quit, or 退出 to stop.")

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in {"exit", "quit", "退出"}:
        break

    if not user_input:
        continue

    chat_messages.append(
        {"role": "user", "content": user_input}
    )

    try:
        completion = client.chat.completions.create(
            model=provider_config["model_id"],
            messages=chat_messages
        )

        assistant_reply = completion.choices[0].message.content
        print(f"\n{provider_config['display_name']}: {assistant_reply}")

        chat_messages.append(
            {"role": "assistant", "content": assistant_reply}
        )

        with open(log_file, "a", encoding="utf-8") as markdown_file:
            markdown_file.write(
                f"\n## 👤 User\n{user_input}\n"
                f"\n## 🤖 {provider_config['display_name']}\n"
                f"{assistant_reply}\n"
            )

    except Exception as error:
        chat_messages.pop()
        print(f"❌ Request failed: {error}")
