import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.output_parsers import StrOutputParser


# 正确的 ChatPromptTemplate 用法,添加 {input} 占位符
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI助手"),
    ("user", "{input}")
])

model = ChatTongyi(model="qwen-max", api_key=os.getenv("TY_TOKEN"))

# 添加 StrOutputParser 将 AIMessage 转换为字符串
output_parser = StrOutputParser()

# 简化的 Chain
chain = prompt | model | output_parser

# invoke 测试
res = chain.invoke({"input": "你是谁？能做什么？"})
print("=== invoke 结果 ===")
print(res)

# stream 测试
print("\n=== stream 结果 ===")
for chunk in chain.stream({"input": "用Python写一个Hello World"}):
    print(chunk, end="", flush=True)

print("\n" + "="*50)
print(f"Chain类型: {type(chain)}")
