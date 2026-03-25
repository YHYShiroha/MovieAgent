# MovieAgent 项目

## 项目简介
MovieAgent 是一个基于 LangChain 技术的智能电影推荐和管理系统。通过集成大模型提示词和智能体技术，用户可以轻松实现电影推荐、搜索和管理功能。本项目旨在提供一个高效、智能的电影助手，提升用户的观影体验。

## 功能特性
- **智能推荐**：基于用户输入的偏好，推荐符合需求的电影。
- **电影搜索**：快速搜索电影信息，包括评分、简介等。
- **可扩展性**：基于 LangChain 框架，便于功能扩展和集成。

## 项目结构说明
### `app.py`
- **作用**: 项目主程序，负责启动用户界面和处理用户请求。
- **主要功能**:
    - 基于 Streamlit 提供交互式用户界面。
    - 处理用户输入并调用智能体服务。

### `agent/react_agent.py`
- **作用**: 定义智能代理系统，结合推理与行动处理用户查询。
- **主要功能**:
    - 初始化代理系统，加载模型、工具和中间件。
    - 提供流式响应机制，逐步生成用户查询的响应。
    - 支持多工具协作，如电影推荐、数据查询和报告生成。

### `agent/tools/agent_tools.py`
- **作用**: 提供智能体使用的工具函数，支持多种任务的执行。
- **主要功能**:
    - 实现电影信息检索与总结功能。
    - 提供天气查询、用户数据获取等辅助工具。
    - 支持报告生成上下文填充，增强智能体的任务处理能力。

### `agent/tools/middleware.py`
- **作用**: 提供工具调用的监控功能，支持动态提示词切换和日志记录。
- **主要功能**:
    - 记录工具调用的参数和返回值。
    - 支持日志输出，便于调试和分析。
    - 动态调整提示词逻辑，优化智能体行为。

### `prompts/report_prompt.txt`
- **作用**: 定义智能体的核心逻辑，包括工具调用规则和行为准则。
- **主要功能**:
    - 规范工具调用的顺序和参数。
    - 定义智能体的行为逻辑和响应模式。

### `utils/tools.py`
- **作用**: 包含通用工具函数，如路径解析和 Base64 编码。
- **主要功能**:
    - 提供文件路径处理和类型检测功能。
    - 支持 API 密钥加载和加密操作。

### `.env`
- **作用**: 配置文件，存储 API 密钥等敏感信息。
- **主要功能**:
    - 提供环境变量配置支持。
    - 确保敏感信息不被上传到公共代码仓库。

### `requirements.txt`
- **作用**: 列出项目依赖的 Python 包，便于快速安装环境。
- **主要功能**:
    - 指定项目运行所需的依赖版本。
    - 支持一键安装所有依赖。

## 环境配置
在运行项目之前，请确保已正确配置 `.env` 文件。以下是 `.env` 文件中需要配置的关键项：
```plaintext
# DASHSCOPE
DASHSCOPE_API_KEY=""

# 和风天气
HEFENG_SECRET_KEY="" # 32字节Ed25519密钥
HEFENG_API_HOST=""
HEFENG_SUB=""
HEFENG_KID=""
```
**注意**：`.env` 文件包含敏感信息，切勿上传到 GitHub 或其他公共代码仓库。

## 安装与运行
1. 克隆项目到本地：
    ```bash
    git clone https://github.com/yhyshiroha/MovieAgent.git
    cd MovieAgent
    ```
2. 安装依赖：
    ```bash
    pip install -r requirements.txt
    ```
3. 配置 `.env` 文件。
4. 上传文件至RAG知识库：
    ```bash
    python rag/vector_store.py
    ```
5. 启动项目：
    ```bash
    streamlit app.py
    ```

## 注意事项
- 本项目的agent、chroma向量数据库、提示词、RAG等相关配置位于 `config\` 中，可以根据自己需要进行调整。
- 目前只支持CSV格式文件导入向量数据库，将文件放入data中，运行 `rag/vector_store.py`即可导入数据。

## 数据集
- **来源**: [全球电影评分数据集](https://www.cnopendata.com/data/m/global/movie-rating.html)
- **用途**: 用于构建知识库，为用户提供电影相关信息的检索服务。

## 鸣谢
本项目基于黑马程序员的项目课程视频实现：[黑马程序员大模型RAG与Agent智能体项目实战教程，基于主流的LangChain技术从大模型提示词到实战项目](https://www.bilibili.com/video/BV1yjz5BLEoY/?p=67&share_source=copy_web&vd_source=bcd772d0e8bc73cadc0ce2fc92dffa55)。
特别感谢黑马程序员提供的优质教程资源，以及数据集的制作者。

## 其他
关于本项目的更多内容，请见我的个人博客：
https://blog.yhyshiroha.cn/article/project-1