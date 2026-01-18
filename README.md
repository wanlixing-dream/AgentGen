# AutoGen 多智能体软件开发团队

基于 AutoGen 框架构建的多智能体协作软件开发系统，通过模拟真实软件开发团队的工作流程，实现从需求分析到代码实现的自动化协作。

## 📁 项目结构

- `autogen_software_team.py` - 核心代码，实现多智能体协作流程
- `requirements.txt` - 项目依赖包列表
- `output.py` - 团队协作生成的比特币价格应用示例
- `README.md` - 项目说明文档

## ✨ 项目特点

- **多智能体协作**：产品经理、工程师、代码审查员、用户代理的完整协作流程
- **真实开发场景**：从需求分析到代码实现的完整软件开发生命周期
- **自动化流程**：智能体间自动传递任务，无需人工干预
- **代码生成与审查**：自动生成可运行的代码并进行质量审查
- **基于 DeepSeek API**：使用 DeepSeek 模型提供强大的代码生成能力

## 🛠️ 环境准备

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

创建 `.env` 文件并配置以下参数：

```bash
# DeepSeek API 配置
DEEPSEEK_API_KEY=your-deepseek-api-key-here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat
```

### 3. 验证环境

确保可以正常调用 DeepSeek API：

```python
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('DEEPSEEK_API_KEY')
if api_key:
    print(f"API Key: {api_key[:8]}...{api_key[-4:]}")
    print(f"Base URL: {os.getenv('DEEPSEEK_BASE_URL', 'https://api.deepseek.com/v1')}")
    print(f"Model: {os.getenv('DEEPSEEK_MODEL', 'deepseek-chat')}")
else:
    print("❌ 未找到 DEEPSEEK_API_KEY 环境变量")
```

## 🎯 快速开始

### 启动软件开发团队协作

```bash
python autogen_software_team.py
```

### 运行流程

1. **🔧 模型客户端初始化** - 连接 DeepSeek API
2. **👥 智能体团队创建** - 初始化四个角色智能体
3. **🚀 团队协作启动** - 开始多智能体对话流程
4. **💬 智能体对话过程**：
   - ProductManager：需求分析和技术规划
   - Engineer：代码实现
   - CodeReviewer：代码审查和优化建议
   - UserProxy：用户测试和反馈
5. **✅ 协作完成** - 生成最终代码文件

## 👥 智能体角色说明

### 🎯 ProductManager（产品经理）
- **职责**：需求分析、技术规划、风险评估
- **输出**：功能模块划分、技术选型建议、验收标准
- **特点**：注重用户体验和产品可行性

### 💻 Engineer（软件工程师）
- **职责**：代码实现、技术方案设计
- **输出**：完整的可运行代码
- **特点**：精通 Python、Streamlit、API 集成

### 🔍 CodeReviewer（代码审查员）
- **职责**：代码质量检查、安全性审查
- **输出**：代码审查报告、优化建议
- **特点**：关注代码规范、性能和安全性

### 👤 UserProxy（用户代理）
- **职责**：代表用户需求、执行测试、提供反馈
- **输出**：测试结果、用户反馈
- **特点**：从用户角度验证功能

## 📊 示例应用：比特币价格监控

本项目演示了如何通过多智能体协作生成一个完整的比特币价格监控应用。

### 应用功能
- ✅ 实时显示比特币当前价格（USD）
- ✅ 显示24小时价格变化趋势
- ✅ 提供价格刷新功能
- ✅ 错误处理和加载状态
- ✅ 简洁美观的 Streamlit 界面

### 技术栈
- **前端框架**：Streamlit
- **数据源**：CoinGecko API
- **编程语言**：Python
- **HTTP 请求**：requests

### 运行生成的应用

```bash
streamlit run output.py
```

## 🔧 自定义配置

### 修改智能体角色

可以通过修改 `system_message` 来自定义智能体的行为：

```python
def create_product_manager(model_client):
    system_message = """
    你是一位经验丰富的产品经理...
    # 在这里自定义角色描述
    """
    return AssistantAgent(
        name="ProductManager",
        model_client=model_client,
        system_message=system_message,
    )
```

### 调整协作流程

可以修改参与者列表和终止条件：

```python
team_chat = RoundRobinGroupChat(
    participants=[
        product_manager,
        engineer, 
        code_reviewer,
        user_proxy
    ],
    termination_condition=TextMentionTermination("TERMINATE"),
    max_turns=20,  # 调整最大轮次
)
```

## 🐛 常见问题

### Q: 智能体没有开始对话？
A: 检查以下几点：
- 确认 `DEEPSEEK_API_KEY` 环境变量配置正确
- 检查网络连接是否正常
- 验证 DeepSeek API 是否可用

### Q: 协作过程中断？
A: 可能原因：
- DeepSeek API 调用限制或配额不足
- 网络超时
- 模型响应异常

### Q: 生成的代码无法运行？
A: 建议：
- 检查依赖包是否完整安装：`pip install -r requirements.txt`
- 验证 CoinGecko API 接口是否可用
- 查看终端错误日志进行调试

## 🚀 进阶扩展

### 自定义开发
- 添加更多智能体角色（如测试工程师、UI设计师、DevOps工程师）
- 实现更复杂的应用场景和业务逻辑
- 集成更多的工具和API
- 优化智能体间的协作策略和流程
- 支持不同的 LLM 提供商（OpenAI、Claude等）

### 技术改进
- 实现代码版本控制集成
- 添加单元测试自动生成
- 支持多语言代码生成
- 优化智能体决策机制

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目：
- 🐛 报告 Bug 或问题
- 💡 提出新的功能建议
- 📝 分享你的实践经验
- ⚡ 优化代码实现

## 📄 许可证

本项目采用 MIT 许可证，详见 LICENSE 文件。

## 🙏 致谢

- [AutoGen](https://github.com/microsoft/autogen) - 微软开源的多智能体框架
- [DeepSeek](https://www.deepseek.com/) - 提供强大的 LLM API 服务




