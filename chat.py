from openai import OpenAI
from datetime import datetime

# 选择：deepseek / kimi / qwen / openai
PROVIDER = "deepseek"

CONFIG = {
    "deepseek": {
        "api_key": "你的DeepSeek_API_KEY",
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-v4-pro",
        "name": "DeepSeek"
    },
    "kimi": {
        "api_key": "你的KIMI_API_KEY",
        "base_url": "https://api.moonshot.ai/v1",
        "model": "kimi-k3",
        "name": "Kimi"
    },
    "qwen": {
        "api_key": "你的百炼_API_KEY",
        "base_url": "https://你的WorkspaceId.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
        "model": "qwen3.7-plus",
        "name": "Qwen"
    },
    "openai": {
        "api_key": "你的OPENAI_API_KEY",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-5.6",
        "name": "OpenAI"
    }
}

cfg = CONFIG[PROVIDER]
client = OpenAI(api_key=cfg["api_key"], base_url=cfg["base_url"])
messages = [{"role": "system", "content": "你是一个友好、准确的AI助手。"}]
file = f"{PROVIDER}_{datetime.now():%Y%m%d_%H%M%S}.md"

print(f"🤖 {cfg['name']} 已启动｜输入 exit 退出")
print(f"📝 聊天记录：{file}")

while True:
    text = input("\n你：").strip()
    if text.lower() in ["exit", "quit", "退出"]:
        break
    messages.append({"role": "user", "content": text})
    try:
        r = client.chat.completions.create(model=cfg["model"], messages=messages)
        answer = r.choices[0].message.content
        print(f"\n{cfg['name']}：{answer}")
        messages.append({"role": "assistant", "content": answer})
        with open(file, "a", encoding="utf-8") as f:
            f.write(f"\n## 👤 我\n{text}\n\n## 🤖 {cfg['name']}\n{answer}\n")
    except Exception as e:
        messages.pop()
        print("❌ 请求失败：", e)
