# 🤖 LLM Markdown Chat

一个简单的 Python 命令行大模型聊天工具，支持 **DeepSeek、Kimi、千问 Qwen 和 OpenAI**。  
程序会在内存中保留当前会话上下文，并自动将每次会话保存为独立的 Markdown 文件。

> 📅 信息核对日期：**2026-08-14**。模型名称、API 接口、访问规则、价格、速率限制和平台政策都可能随时变化。

## ✨ 这个项目能做什么

- 💬 支持带上下文的多轮对话
- 📝 每次启动都会创建一个独立的 `.md` 文件
- 🔄 可轻松切换 DeepSeek / Kimi / Qwen / OpenAI
- 🧩 四家均采用 OpenAI Python SDK 风格调用
- 📁 不同会话分别保存，不会全部写进同一个文件
- 🐍 项目足够小巧，无需框架即可阅读和修改

## 🚀 快速开始

安装 SDK：

```bash
pip install -U openai
```

运行程序：

```bash
python chat.py
```

在 `chat.py` 中选择模型厂商：

```python
PROVIDER = "deepseek"
```

可选值：

```text
deepseek
kimi
qwen
openai
```

然后填写你需要使用的平台 API Key。

## 🧠 当前主要模型概览

| 厂商 | 推荐旗舰模型 | 其他实用模型 | 主要使用场景 |
|---|---|---|---|
| DeepSeek | `deepseek-v4-pro` | `deepseek-v4-flash` | 推理、编程、Agent、工具调用 |
| Kimi | `kimi-k3` | `kimi-k2.7-code`、`kimi-k2.7-code-highspeed`、`kimi-k2.6` | 长上下文、编程、多模态任务、Agent |
| Qwen | `qwen3.8-max` | `qwen3.7-plus`、`qwen3.7-flash` | 通用推理、编程、多模态、Agent |
| OpenAI | `gpt-5.6` | `gpt-5.6-terra`、`gpt-5.6-luna` | 专业推理、编程、工具调用、高并发应用 |

### 🔵 DeepSeek

聊天：https://chat.deepseek.com  
开发者平台：https://platform.deepseek.com  
API Base URL：`https://api.deepseek.com`

DeepSeek 当前通过 API 提供 `deepseek-v4-pro` 和 `deepseek-v4-flash`。`deepseek-v4-pro` 是旗舰选择，更适合复杂推理、编程和 Agent 工作流；`deepseek-v4-flash` 更偏速度和成本，适合普通聊天、批量任务和对延迟敏感的应用。DeepSeek V4 支持可调节的推理强度，API 仍兼容 OpenAI 风格的 Chat Completions。

一个普通的 Python 调用示例如下：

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

聊天：https://www.kimi.com  
开发者平台：https://platform.kimi.com  
中国区 API Base URL：`https://api.moonshot.cn/v1`

Kimi 当前旗舰模型是 `kimi-k3`。它支持 **100 万 Token 上下文窗口**和视觉理解，主要面向长程编程任务、知识工作、深度推理和 Agent 场景。`kimi-k2.7-code` 专注于编程，`kimi-k2.7-code-highspeed` 则提供更快的代码模型选择。`kimi-k2.6` 是能力较强的通用多模态模型，支持文本、图片和视频输入。

对于大多数新项目，可以优先从 `kimi-k3` 开始：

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

### ☁️ Qwen / 阿里云百炼

Qwen：[https://www.qwen.ai ](https://www.qianwen.com/) 
阿里云百炼：https://bailian.console.aliyun.com

当前高阶 Qwen 模型是 `qwen3.8-max`。如果希望在能力和日常成本之间取得平衡，`qwen3.7-plus` 是很实用的选择；`qwen3.7-flash` 则更适合速度优先和成本敏感型任务。

阿里云百炼使用按地域划分的接口。例如：

```text
北京：
https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/compatible-mode/v1

东京：
https://{WorkspaceId}.ap-northeast-1.maas.aliyuncs.com/compatible-mode/v1
```

请将 `{WorkspaceId}` 替换为你在百炼 Workspace 中显示的实际 ID。

使用 `qwen3.8-max` 的示例：

```python
from openai import OpenAI
import os

client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

messages = [{"role": "user", "content": "你是谁"}]
completion = client.chat.completions.create(
    model="qwen3.8-max",  # 您可以按需更换为其它深度思考模型
    messages=messages,
    extra_body={"enable_thinking": True},
    stream=True
)
is_answering = False  # 是否进入回复阶段
print("\n" + "=" * 20 + "思考过程" + "=" * 20)
for chunk in completion:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
        if not is_answering:
            print(delta.reasoning_content, end="", flush=True)
    if hasattr(delta, "content") and delta.content:
        if not is_answering:
            print("\n" + "=" * 20 + "完整回复" + "=" * 20)
            is_answering = True
        print(delta.content, end="", flush=True)
```

如果你的账号使用的是其他阿里云地域，请使用该地域实际显示的 Base URL，不要直接照搬北京示例。

### 🟢 OpenAI

ChatGPT：https://chatgpt.com  
开发者平台：https://platform.openai.com  
API Base URL：`https://api.openai.com/v1`

当前 GPT-5.6 系列包含 **GPT-5.6 Sol、GPT-5.6 Terra 和 GPT-5.6 Luna**。API 别名 `gpt-5.6` 会路由到 **GPT-5.6 Sol**，它是面向复杂专业任务的旗舰模型。`gpt-5.6-terra` 在能力和成本之间做平衡，而 `gpt-5.6-luna` 更适合成本敏感和高并发工作负载。

GPT-5.6 Sol 同时支持 Chat Completions 和较新的 Responses API。本项目使用 Chat Completions，以便代码结构与其他厂商保持相近：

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

## 💬 完整的多轮对话 + Markdown 记录示例

持续对话最重要的部分是 `chat_messages` 列表。每一轮用户消息和 AI 回复都会追加进这个列表，下一次请求时再次把完整列表发送给模型。

下面就是本项目采用的核心模式：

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

每次启动程序都会创建一个新的文件，例如：

```text
deepseek_20260814_231530.md
deepseek_20260814_234012.md
kimi_20260815_001205.md
```

所以整体逻辑很简单：

```text
一次程序启动 = 一次对话 = 一个 Markdown 文件
```

Markdown 文件用于方便阅读和归档。内存中的 `chat_messages` 列表只负责当前程序运行期间的上下文。重新启动程序后，会开始一段新的对话。

## ⚠️ 重要说明

AI 平台变化非常快。**科技公司可能随时修改模型名称、模型可用性、API 地址、SDK 兼容性、价格、速率限制、认证规则、地区可用性或使用政策。**

本仓库只是一个示例项目，并不是任何厂商 API 的永久规范。在用于生产环境之前，开发者应始终重新核对对应厂商当前的官方文档和控制台配置，并根据自己账号和所在地域实际可用的 API 行为调整代码。

**始终应以厂商当前官方文档、控制台配置以及真实 API 返回结果作为最终依据。**
