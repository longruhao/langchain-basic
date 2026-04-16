# LangChain 基础学习与实战

本项目记录了 LangChain 框架的完整学习过程和实战案例，涵盖从 OpenAI SDK 基础到 RAG 应用开发、Agent 智能体实现的完整技术栈。

## 📚 项目结构

```

langchain_basic/
├── P1_OpenAI库的基础使用/          # OpenAI SDK 基础
│   ├── 01测试APIKEY的使用.py
│   ├── 02OpenAI库的基础使用.py
│   ├── 03OpenAI库的流式输出.py
│   └── 04OpenAI库附带历史消息调用模型.py
│
├── P2_提示词优化/                   # 提示词工程案例
│   ├── 01提示词优化案例_金融文本分类.py
│   ├── 02Json的基础使用.py
│   ├── 03提示词优化案例_金融信息抽取.py
│   └── 04提示词优化案例_金融文本匹配判断.py
│
├── P3_LangChainRAG开发/            # LangChain 核心功能
│   ├── 02LangChain访问阿里云通义千问大模型.py
│   ├── 03LangChain访问Ollama本地模型.py
│   ├── 04LangChain的流式输出.py
│   ├── 10通用提示词模板.py
│   ├── 11FewShot提示词模板.py
│   ├── 14Chain的基础使用.py
│   ├── 17StrOutputParser解析器.py
│   ├── 18JsonOutputParser解析器.py
│   ├── 22CSVLoader的使用.py
│   ├── 23JSONLoader的使用.py
│   ├── 24PyPDFLoader的使用.py
│   ├── 25TextLoader和文档分割器.py
│   ├── 26内存向量存储.py
│   ├── 27外部向量持久化存储.py
│   └── 28向量检索构建提示词.py
│
├── P4_RAG项目案例/                  # 完整 RAG 应用
│   ├── rag.py                       # RAG 主服务
│   ├── knowledge_base.py            # 知识库管理
│   ├── vector_stores.py             # 向量存储服务
│   ├── file_history_store.py        # 会话历史存储
│   ├── config_data.py               # 配置文件
│   └── app_qa.py                    # QA 应用入口
│
└── P5_Agent智能体/                  # Agent 开发实战
    ├── 01Agent智能体初体验.py
    ├── 02Agent的stream流式输出.py
    ├── 03ReAct案例.py
    └── 04middleware中间件.py
```
## 🚀 快速开始

### 环境要求

- Python 3.10+
- Conda（推荐）或 pip

### 安装步骤

#### 方法一：使用 Conda（推荐）

```
bash
# 1. 创建虚拟环境
conda create -n langchain_basic python=3.10 -y

# 2. 激活环境
conda activate langchain_basic

# 3. 安装依赖
pip install -r requirements.txt
```
#### 方法二：使用 pip

```
bash
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt
```
### 配置环境变量

本项目使用**系统/用户级别的环境变量**来管理 API Key，无需 `.env` 文件。

#### Windows PowerShell（永久设置）

```
powershell
# 以管理员身份运行 PowerShell，执行：
[System.Environment]::SetEnvironmentVariable('DASHSCOPE_API_KEY', 'sk-your-api-key-here', 'User')
```
#### 验证配置

```
powershell
# 检查环境变量是否设置成功
echo $env:DASHSCOPE_API_KEY

# 测试 Python 能否读取
python -c "import os; print(os.getenv('DASHSCOPE_API_KEY'))"
```
> ⚠️ **重要**：设置环境变量后，需要**重启终端或 IDE** 才能生效。

### 获取 API Key

#### 阿里云通义千问

1. 访问 [阿里云 DashScope 控制台](https://dashscope.console.aliyun.com/)
2. 登录阿里云账号
3. 进入 "API-KEY管理" 页面
4. 创建或复制 API Key（格式：`sk-xxxxxxxxxx`）

#### Ollama 本地模型（可选）

如果需要使用本地模型：

1. 下载并安装 [Ollama](https://ollama.com/)
2. 拉取模型：
   ```
bash
   ollama pull qwen3:4b
   ```
3. 启动 Ollama 服务（通常自动启动）

## 📖 学习内容

### P1 - OpenAI SDK 基础

学习 OpenAI Python SDK 的基本使用方法：

- ✅ API Key 配置与测试
- ✅ 基础聊天补全调用
- ✅ 流式输出实现
- ✅ 历史消息管理
- ✅ 兼容 OpenAI 格式的本地模型（Ollama）

**关键代码示例：**

```
python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",  # Ollama
    api_key="ollama"
)

completion = client.chat.completions.create(
    model="qwen3:4b",
    messages=[
        {"role": "user", "content": "你好"}
    ],
    stream=True
)

for chunk in completion:
    print(chunk.choices[0].delta.content, end="")
```
### P2 - 提示词优化

掌握提示词工程的核心技巧：

- ✅ Few-Shot Learning（少样本学习）
- ✅ JSON 格式化输出
- ✅ 金融文本分类
- ✅ 信息抽取任务
- ✅ 文本匹配判断

**应用场景：**
- 金融新闻自动分类
- 结构化数据抽取（日期、金额、公司名等）
- 语义相似度判断

### P3 - LangChain RAG 开发

深入学习 LangChain 框架的核心组件：

#### 模型集成
- 阿里云通义千问（云端）
- Ollama 本地模型
- 流式输出支持

#### Prompt Engineering
- `PromptTemplate` - 基础模板
- `ChatPromptTemplate` - 聊天模板
- Few-Shot 示例模板
- 模板格式化与调用

#### Chain & Runnable
- `RunnableSequence` - 链式调用
- `RunnableLambda` - 自定义函数
- `RunnablePassthrough` - 透传数据
- 输出解析器（Str/Json）

#### 文档处理
- `CSVLoader` - CSV 文件加载
- `JSONLoader` - JSON 文件加载
- `PyPDFLoader` - PDF 文件加载
- `TextLoader` - 文本文件加载
- `RecursiveCharacterTextSplitter` - 递归文本分割

#### 向量存储
- `InMemoryVectorStore` - 内存向量存储
- `Chroma` - ChromaDB 持久化存储
- 嵌入模型（DashScope Embeddings）
- 相似度检索

### P4 - RAG 项目案例

完整的知识库问答系统实战：

#### 核心功能
- 📁 文件上传与管理（TXT/PDF/CSV）
- 🔍 智能检索增强生成
- 💬 多轮对话与会话记忆
- 🔄 MD5 去重机制
- 🗄️ ChromaDB 向量数据库
- 📝 长期会话历史存储

#### 项目架构

```

RAG 系统架构：
用户提问 → 向量检索 → 参考资料 + 历史对话 → LLM → 专业回答
```
#### 关键技术点

**1. 知识库服务（KnowledgeBaseService）**
```
python
class KnowledgeBaseService:
    def upload_by_str(self, data: str, filename):
        # MD5 去重检查
        # 文本分割
        # 向量化存储
        pass
```
**2. 向量存储服务（VectorStoreService）**
```
python
class VectorStoreService:
    def get_retriever(self):
        # 返回检索器，用于 Chain
        return self.vector_store.as_retriever()
```
**3. RAG 服务（RagService）**
```
python
class RagService:
    def __get_chain(self):
        # 构建完整的 RAG Chain
        # 检索 → 格式化 → 提示词 → LLM → 解析
        pass
```
**4. 会话历史管理**
- 基于文件的长期记忆
- `RunnableWithMessageHistory` 集成
- 自动保存和加载对话历史

### P5 - Agent 智能体

探索 AI Agent 的开发与实践：

- ✅ ReAct 模式（Reasoning + Acting）
- ✅ 工具调用（Tool Calling）
- ✅ Stream 流式输出
- ✅ Middleware 中间件
- ✅ 自定义工具开发

**Agent 工作流程：**
```

用户问题 → Agent 思考 → 选择工具 → 执行工具 → 观察结果 → 生成回答
```
## 🛠️ 技术栈

| 类别 | 技术 | 说明 |
|------|------|------|
| **核心框架** | LangChain | LLM 应用开发框架 |
| **向量数据库** | ChromaDB | 轻量级向量存储 |
| **云端模型** | 阿里云通义千问 | qwen-max / qwen-plus |
| **本地模型** | Ollama | qwen3:4b 等开源模型 |
| **嵌入模型** | DashScope Embeddings | text-embedding-v4 |
| **SDK** | OpenAI Python SDK | 标准化接口 |
| **文档处理** | PyPDF, jq | PDF 和 JSON 解析 |

## 📝 常见问题

### 1. 模型名称错误

❌ **错误**：使用 `qwen3-max`（不存在的模型）  
✅ **正确**：使用 `qwen-max`、`qwen-plus`、`qwen-turbo`

### 2. API Key 配置问题

如果遇到 `AuthenticationError` 或 `No api key provided`：

```
powershell
# 检查环境变量
echo $env:DASHSCOPE_API_KEY

# 重新设置
[System.Environment]::SetEnvironmentVariable('DASHSCOPE_API_KEY', 'sk-your-key', 'User')

# 重启终端或 IDE
```
### 3. LangChain 类型错误

**错误**：`Expected mapping type as input to PromptTemplate. Received <class 'str'>`

**原因**：Chain 中 Model 输出的是 `AIMessage`，不能直接传给下一个 Prompt

**解决**：添加 `StrOutputParser` 进行类型转换

```
python
from langchain_core.output_parsers import StrOutputParser

chain = prompt | model | StrOutputParser()
```
### 4. Ollama 连接失败

确保：
1. Ollama 服务正在运行
2. 模型已下载：`ollama pull qwen3:4b`
3. 端口 11434 未被占用

### 5. ChromaDB 持久化问题

向量数据库存储在 `chroma_db/` 目录，该目录已在 `.gitignore` 中排除，不会被提交到 Git。

## 🔒 安全注意事项

1. **不要提交 API Key** - 使用环境变量管理敏感信息
2. **`.env` 文件已忽略** - 如果使用 `.env`，确保在 `.gitignore` 中
3. **向量数据库和聊天记录** - 已配置为忽略，保护隐私数据
4. **定期更新依赖** - 保持库版本最新，修复安全漏洞

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

MIT License

## 📧 联系方式

- GitHub: [@longruhao](https://github.com/longruhao)
- 项目地址: [https://github.com/longruhao/langchain_basic](https://github.com/longruhao/langchain_basic)

---

⭐ 如果这个项目对你有帮助，请给个 Star！
