#!/bin/bash

echo "========================================"
echo "比特币价格追踪器 - 启动脚本"
echo "========================================"
echo ""

# 检查是否安装了Python
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到Python，请先安装Python 3.9+"
    exit 1
fi

echo "[信息] 检测到Python环境"
python3 --version

echo ""
echo "[信息] 检查依赖包..."
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo "[信息] 正在安装依赖包..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[错误] 依赖包安装失败"
        exit 1
    fi
else
    echo "[信息] 依赖包已安装"
fi

echo ""
echo "[信息] 启动Streamlit应用..."
echo "[信息] 应用将在浏览器中自动打开"
echo "[信息] 按 Ctrl+C 停止应用"
echo ""

streamlit run bitcoin_price_app.py
