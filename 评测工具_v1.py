import sys,os
import json
sys.stdout.reconfigure(encoding='utf-8')
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
client = OpenAI(
    api_key=api_key, 
    base_url="https://api.deepseek.com"
    )
def ask_ai(question):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages = [
            {"role":"user","content":question},
        ],
    )
    return response.choices[0].message.content
questions = []#准备一个空列表
with open("题库.txt","r", encoding="utf-8") as f:
    for line in f:
        q=line.strip()
        if q:#如果这一行不是空的
            questions.append(q)#把每一行的问题添加到列表中
print(f"读到第{len(questions)}道题\n")
results = []#准备一个空列表
for i,q in enumerate(questions,start=1):
    print(f"[{i}/{len(questions)}] ❓ {q}")
    answer = ask_ai(q)
    print(f"           🤖 {answer[:50]}...")
    results.append({
        "id": i,
        "question": q,
        "answer": answer
        })
with open("测评结果.json","w", encoding="utf-8") as f:
    json.dump(results,f,ensure_ascii=False,indent=2)
print(f"\n✅ 完成！结果已存到测评结果.json")
print(f"📊 一共调用了 AI {len(results)} 次")
