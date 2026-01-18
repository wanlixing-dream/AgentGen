# 快速开始指南

## 🚀 快速启动（3步）

### 方法1：使用启动脚本（推荐）

**Windows用户：**
```bash
双击运行 run.bat
```

**Linux/Mac用户：**
```bash
chmod +x run.sh
./run.sh
```

### 方法2：手动启动

1. **安装依赖**
```bash
pip install -r requirements.txt
```

2. **运行应用**
```bash
streamlit run bitcoin_price_app.py
```

3. **访问应用**
   - 浏览器会自动打开应用
   - 或手动访问：http://localhost:8501

## 📋 前置要求

- ✅ Python 3.9 或更高版本
- ✅ 稳定的网络连接（用于访问 CoinGecko API）
- ✅ 现代浏览器（Chrome、Firefox、Safari、Edge）

## 🔍 验证安装

运行以下命令检查环境：

```bash
# 检查Python版本
python --version

# 检查依赖包
pip list | grep streamlit
pip list | grep requests
```

## ⚠️ 常见问题

### 1. 端口被占用

如果8501端口被占用，Streamlit会自动使用下一个可用端口（8502、8503等）

### 2. 网络连接错误

- 检查网络连接
- 确认可以访问 https://api.coingecko.com
- 如果使用代理，可能需要配置代理设置

### 3. 依赖安装失败

```bash
# 尝试使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4. 模块导入错误

确保在项目目录下运行：
```bash
cd bitcoin_price_app
streamlit run bitcoin_price_app.py
```

## 📱 使用应用

1. **查看价格**：应用启动后自动加载最新价格
2. **刷新数据**：点击"🔄 刷新数据"按钮
3. **查看趋势**：根据24小时涨跌幅查看市场趋势
4. **查看详情**：点击"📊 数据说明"展开查看详细信息

## 🛠️ 开发模式

如果需要修改代码并实时查看效果：

```bash
streamlit run bitcoin_price_app.py --server.runOnSave true
```

这样修改代码后会自动重新加载。

## 📞 获取帮助

- 查看完整文档：README.md
- 检查代码语法：`python -m py_compile bitcoin_price_app.py`
- 查看Streamlit文档：https://docs.streamlit.io
