# Smart-Service-Online-LLM

## 项目简介

本项目旨在利用大模型技术构建一个智能在线客服系统，专注于多轮对话能力，以提供更自然、高效的用户交互体验。系统通过集成自然语言理解（NLU）、对话管理（DM）和自然语言生成（NLG）等核心模块，能够理解用户意图、管理对话流程并生成智能回复。

## 核心功能

*   **多轮对话支持**：系统具备记忆能力和上下文推理能力，能够进行连续的多轮对话，处理复杂任务。
*   **自然语言理解 (NLU)**：对用户输入进行深度理解，提取领域、意图和槽位信息，并将其处理为结构化数据。
*   **对话管理 (DM)**：控制对话流程和逻辑，跟踪对话状态，维护上下文，并根据用户输入和上下文状态决定系统响应策略。
*   **自然语言生成 (NLG)**：将系统动作转化为自然语言回复，确保对话的流畅性和自然性。
*   **Rasa 框架集成**：利用 Rasa 这一企业级对话 AI 框架，构建和管理复杂的对话系统和聊天机器人。

## 技术栈

本项目主要采用以下技术和框架：

*   **对话 AI 框架**：Rasa (包括 Rasa Open Source 和 Rasa Pro)
*   **Python 包管理器**：uv (用于高效安装 Rasa Pro)
*   **自然语言处理**：Jieba (中文分词), Transformers (预训练语言模型)
*   **深度学习**：PyTorch (用于模型训练，如 BERT-base-chinese)
*   **外部 API**：心知天气 API (用于天气查询案例)

## 项目架构

本项目基于 Rasa 的 Pipeline 模式构建，主要包含以下组件：

*   **NLU Pipeline**：负责用户输入的意图分类、实体提取、响应选择等。
*   **Dialogue Policies**：根据对话状态预测下一步动作，管理对话流程。
*   **Action Server**：运行自定义动作，如调用外部 API。
*   **Input/Output Channels**：连接消息和语音频道。

## 环境搭建

以下是搭建项目环境的步骤，以 Rasa Pro 为例：

1.  **创建并激活虚拟环境** (推荐 Python 3.10 或 3.11)：
    ```bash
    conda create -n rasa python=3.11
    conda activate rasa
    ```
2.  **配置国内镜像源** (可选，但推荐加速安装)：
    ```bash
    pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple/
    ```
3.  **安装 uv** (Rust 编写的 Python 包管理器，推荐用于 Rasa Pro 安装)：
    ```bash
    pip install uv
    ```
4.  **安装 Rasa Pro**：
    ```bash
    uv pip install rasa-pro
    ```
5.  **配置 uv 为清华源** (根据操作系统选择)：
    *   **Windows CMD**: `setx UV_INDEX_URL "https://pypi.tuna.tsinghua.edu.cn/simple"` (执行后需重启终端)
    *   **Linux**: 
        ```bash
        sudo bash -c 'echo "export UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple" >> /etc/profile'
        source /etc/profile
        ```
6.  **申请并配置 Rasa Pro 许可证**：
    *   访问 [https://rasa.com/rasa-pro-developer-edition-license-key-request/](https://rasa.com/rasa-pro-developer-edition-license-key-request/) 申请许可证。
    *   将许可证添加到环境变量 (根据操作系统选择)：
        *   **Linux**: 
            ```bash
            sudo bash -c 'echo "export RASA_PRO_LICENSE=你的许可证" >> /etc/profile'
            source /etc/profile
            ```
        *   **Windows CMD**: `setx RASA_PRO_LICENSE "你的许可证"`
        *   **Windows PowerShell**: `[System.Environment]::SetEnvironmentVariable("RASA_PRO_LICENSE", "你的许可证", [System.EnvironmentVariableTarget]::User)`
7.  **验证 Rasa 安装** (关闭并重新打开终端，激活虚拟环境后)：
    ```bash
    rasa --version
    ```

## 项目结构

典型的 Rasa 项目结构如下：

```
./
├── data/             # 存放训练数据 (nlu.yml, rules.yml, stories.yml)
├── actions/          # 存放自定义动作 (如 action_weather_form_submit.py, fallback.py)
├── models/           # 存放训练好的模型
├── tests/            # 存放测试故事数据
├── config.yml        # 配置 NLU 组件和对话策略
├── domain.yml        # 定义机器人操作 (意图、实体、槽、响应、动作等)
├── endpoints.yml     # 外部服务配置 (Action Server, LLM 模型组等)
└── credentials.yml   # 凭据配置，用于对接消息平台
```

## 案例：天气查询机器人

本项目包含一个基于 NLU 的天气查询机器人案例，能够与用户进行对话，并调用外部 API 查询指定地区三日内的天气信息。

### 关键文件示例：

*   **`config.yml`**：配置 NLU Pipeline (JiebaTokenizer, LanguageModelFeaturizer, DIETClassifier 等) 和 Dialogue Policies (MemoizationPolicy, RulePolicy, TEDPolicy)。
*   **`domain.yml`**：定义意图 (greet, goodbye, ask_weather 等)、实体 (location, date)、槽位、表单 (weather_form) 和机器人响应。
*   **`actions/weather_form_submit.py`**：自定义动作，用于在天气表单填充完成后，调用心知天气 API 获取天气数据并回复用户。
*   **`actions/fallback.py`**：自定义回退动作，在策略置信度低时执行。

## 使用说明

待补充...

## 贡献

欢迎对本项目进行贡献。如果您有任何建议或发现 Bug，请提交 Issue 或 Pull Request。

## 许可证

本项目采用 MIT 许可证。详情请参阅 `LICENSE` 文件。
