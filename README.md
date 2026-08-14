# 🤖 LLM Markdown Chat

一个极简 Python 命令行聊天工具，支持 **DeepSeek、Kimi、千问 Qwen、OpenAI**。程序运行期间保留上下文，每次启动都会自动创建一个新的 `.md` 聊天记录，不会把不同会话混在一起。

## 🚀 安装

```bash
pip install -U openai
```

运行：

```bash
python chat.py
```

打开 `chat.py`，修改：

```python
PROVIDER = "deepseek"
```

可选：

```text
deepseek
kimi
qwen
openai
```

再把对应的 `api_key` 改成自己的即可。

## 1. 🔵 DeepSeek

官网：https://chat.deepseek.com  
开发平台：https://platform.deepseek.com  
Base URL：`https://api.deepseek.com`  
模型：`deepseek-v4-pro` / `deepseek-v4-flash`

调用核心：

```python
client = OpenAI(api_key="你的DeepSeek_API_KEY", base_url="https://api.deepseek.com")
r = client.chat.completions.create(model="deepseek-v4-pro", messages=messages)
```

## 2. 🌙 Kimi

官网：https://www.kimi.com  
开发平台：https://platform.kimi.ai  
Base URL：`https://api.moonshot.ai/v1`  
模型：`kimi-k3`

调用核心：

```python
client = OpenAI(api_key="你的KIMI_API_KEY", base_url="https://api.moonshot.ai/v1")
r = client.chat.completions.create(model="kimi-k3", messages=messages)
```

## 3. ☁️ 千问 Qwen / 阿里云百炼

官网：https://www.qwen.ai  
开发平台：https://bailian.console.aliyun.com  

北京地域推荐 Base URL：

```text
https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/compatible-mode/v1
```

示例模型：`qwen3.7-plus`

调用核心：

```python
client = OpenAI(
    api_key="你的百炼_API_KEY",
    base_url="https://你的WorkspaceId.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)
r = client.chat.completions.create(model="qwen3.7-plus", messages=messages)
```

`WorkspaceId` 在阿里云百炼控制台查看。不同地域的 Base URL 不同，请以控制台和官方文档为准。

## 4. 🟢 OpenAI

官网：https://chatgpt.com  
开发平台：https://platform.openai.com  
Base URL：`https://api.openai.com/v1`  
推荐模型：`gpt-5.6`

调用核心：

```python
client = OpenAI(api_key="你的OPENAI_API_KEY", base_url="https://api.openai.com/v1")
r = client.chat.completions.create(model="gpt-5.6", messages=messages)
```

## 💬 持续对话原理

每轮把用户和 AI 的内容继续放进 `messages`：

```python
messages.append({"role": "user", "content": text})
messages.append({"role": "assistant", "content": answer})
```

下一轮再次发送整个 `messages`，模型就能继续当前上下文。

## 📝 Markdown 自动保存

每次启动都会生成独立文件，例如：

```text
deepseek_20260814_231530.md
deepseek_20260814_234012.md
kimi_20260815_001205.md
```

因此：

```text
一次启动 = 一个独立会话 = 一个新的 .md 文件
```

输入 `exit`、`quit` 或 `退出` 即可结束。

> 📌 API 模型名称和接口可能随厂商更新。本 README 信息核对于 2026-08-14，正式使用时以各厂商官方开发者平台为准。
