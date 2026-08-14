# 🤖 LLM Markdown Chat

A simple Python CLI for chatting with **DeepSeek, Kimi, Qwen, and OpenAI**.  
The program keeps the current conversation context in memory and automatically saves each session as a separate Markdown file.

> 📅 Information checked on **2026-08-14**. Model names, API endpoints, access rules, pricing, rate limits, and platform policies may change at any time.

## ✨ What this project does

- 💬 Multi-turn conversation with context
- 📝 One independent `.md` file for each new session
- 🔄 Easy switching between DeepSeek, Kimi, Qwen, and OpenAI
- 🧩 Uses the OpenAI Python SDK style for all four providers
- 📁 Keeps different conversations separate instead of writing everything into one file
- 🐍 Small enough to read and modify without a framework

## 🚀 Quick start

Install the SDK:

```bash
pip install -U openai
```

Run the program:

```bash
python chat.py
```

In `chat.py`, select a provider:

```python
PROVIDER = "deepseek"
```

Available values:

```text
deepseek
kimi
qwen
openai
```

Then replace the API key for the provider you want to use.

## 🧠 Current model overview

| Provider | Recommended flagship | Other useful models | Main use cases |
|---|---|---|---|
| DeepSeek | `deepseek-v4-pro` | `deepseek-v4-flash` | Reasoning, coding, agents, tool use |
| Kimi | `kimi-k3` | `kimi-k2.7-code`, `kimi-k2.7-code-highspeed`, `kimi-k2.6` | Long-context work, coding, multimodal tasks, agents |
| Qwen | `qwen3.8-max` | `qwen3.7-plus`, `qwen3.7-flash` | General reasoning, coding, multimodal work, agents |
| OpenAI | `gpt-5.6` | `gpt-5.6-terra`, `gpt-5.6-luna` | Professional reasoning, coding, tools, high-volume applications |

### 🔵 DeepSeek

Chat: https://chat.deepseek.com  
Developer platform: https://platform.deepseek.com  
API Base URL: `https://api.deepseek.com`

DeepSeek currently provides `deepseek-v4-pro` and `deepseek-v4-flash` through its API. `deepseek-v4-pro` is the flagship choice for harder reasoning, coding, and Agent workflows. `deepseek-v4-flash` is the faster and more economical option for ordinary conversations, batch work, and latency-sensitive applications. DeepSeek V4 supports adjustable reasoning effort, and the API remains compatible with OpenAI-style Chat Completions.

A normal Python call looks like this:

```python
from openai import OpenAI

api_key = "YOUR_DEEPSEEK_API_KEY"
base_url = "https://api.deepseek.com"
model_id = "deepseek-v4-pro"

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."},
    {"role": "user", "content": "Explain what an API is in simple terms."}
]

completion = client.chat.completions.create(
    model=model_id,
    messages=chat_messages
)

assistant_reply = completion.choices[0].message.content
print(assistant_reply)
```

### 🌙 Kimi / Moonshot AI

Chat: https://www.kimi.com  
Developer platform: https://platform.kimi.com  
China API Base URL: `https://api.moonshot.cn/v1`

Kimi's current flagship is `kimi-k3`. It supports a **1M-token context window** and visual understanding, and is aimed at long-running coding tasks, knowledge work, deep reasoning, and Agent scenarios. `kimi-k2.7-code` is specialized for coding, while `kimi-k2.7-code-highspeed` provides a faster coding option. `kimi-k2.6` is a strong general multimodal model supporting text, image, and video inputs.

For most new projects, start with `kimi-k3`:

```python
from openai import OpenAI

api_key = "YOUR_KIMI_API_KEY"
base_url = "https://api.moonshot.cn/v1"
model_id = "kimi-k3"

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."},
    {"role": "user", "content": "Give me three practical uses of large language models."}
]

completion = client.chat.completions.create(
    model=model_id,
    messages=chat_messages
)

assistant_reply = completion.choices[0].message.content
print(assistant_reply)
```

### ☁️ Qwen / Alibaba Cloud Model Studio

Qwen: https://www.qwen.ai  
Alibaba Cloud Model Studio: https://bailian.console.aliyun.com

The current high-end Qwen model is `qwen3.8-max`. For a more balanced everyday option, `qwen3.7-plus` is useful, while `qwen3.7-flash` is designed for faster and more cost-sensitive workloads.

Alibaba Cloud Model Studio uses region-specific endpoints. For example:

```text
Beijing:
https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/compatible-mode/v1

Tokyo:
https://{WorkspaceId}.ap-northeast-1.maas.aliyuncs.com/compatible-mode/v1
```

Replace `{WorkspaceId}` with the ID shown in your Model Studio workspace.

Example using `qwen3.8-max`:

```python
from openai import OpenAI

api_key = "YOUR_QWEN_API_KEY"
workspace_id = "YOUR_WORKSPACE_ID"
base_url = (
    f"https://{workspace_id}.cn-beijing.maas.aliyuncs.com/"
    "compatible-mode/v1"
)
model_id = "qwen3.8-max"

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."},
    {"role": "user", "content": "Summarize the advantages of Python for beginners."}
]

completion = client.chat.completions.create(
    model=model_id,
    messages=chat_messages
)

assistant_reply = completion.choices[0].message.content
print(assistant_reply)
```

If your account uses another Alibaba Cloud region, use the actual Base URL shown by that region instead of copying the Beijing example.

### 🟢 OpenAI

ChatGPT: https://chatgpt.com  
Developer platform: https://platform.openai.com  
API Base URL: `https://api.openai.com/v1`

The current GPT-5.6 family includes **GPT-5.6 Sol, GPT-5.6 Terra, and GPT-5.6 Luna**. The API alias `gpt-5.6` routes to **GPT-5.6 Sol**, the frontier model intended for complex professional work. `gpt-5.6-terra` balances intelligence and cost, while `gpt-5.6-luna` targets cost-sensitive, high-volume workloads.

GPT-5.6 Sol supports both Chat Completions and the newer Responses API. This project uses Chat Completions so the code remains structurally similar to the other providers:

```python
from openai import OpenAI

api_key = "YOUR_OPENAI_API_KEY"
base_url = "https://api.openai.com/v1"
model_id = "gpt-5.6"

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

chat_messages = [
    {"role": "system", "content": "You are a helpful and accurate assistant."},
    {"role": "user", "content": "Explain recursion with a simple example."}
]

completion = client.chat.completions.create(
    model=model_id,
    messages=chat_messages
)

assistant_reply = completion.choices[0].message.content
print(assistant_reply)
```

## 💬 Complete multi-turn chat + Markdown logging example

The important part of continuous conversation is the `chat_messages` list. Each user message and assistant reply is appended to the list, and the complete list is sent again on the next request.

The following is the core pattern used by this project:

```python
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
```

Each program launch creates a new file, for example:

```text
deepseek_20260814_231530.md
deepseek_20260814_234012.md
kimi_20260815_001205.md
```

So the behavior is simple:

```text
one program launch = one conversation = one Markdown file
```

The Markdown file is meant for easy reading and archiving. The in-memory `chat_messages` list provides context only while the current program is running. Starting the program again begins a new conversation.

## ⚠️ Important notice

AI platforms evolve very quickly. **Technology companies may change model names, model availability, API endpoints, SDK compatibility, pricing, rate limits, authentication rules, regional availability, or usage policies at any time.**

This repository is an example project, not a permanent specification of any provider's API. Before using it in production, developers should always verify the current information in the provider's official documentation and console, and adjust the code according to the actual API behavior available to their account and region.

**Always treat the provider's current official documentation, console configuration, and real API response as the final source of truth.**
