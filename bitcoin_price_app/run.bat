@echo off
echo ========================================
echo 比特币价格追踪器 - 启动脚本
echo ========================================
echo.

REM 检查是否安装了Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.9+
    pause
    exit /b 1
)

echo [信息] 检测到Python环境
python --version

echo.
echo [信息] 检查依赖包...
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo [信息] 正在安装依赖包...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖包安装失败
        pause
        exit /b 1
    )
) else (
    echo [信息] 依赖包已安装
)

echo.
echo [信息] 启动Streamlit应用...
echo [信息] 应用将在浏览器中自动打开
echo [信息] 按 Ctrl+C 停止应用
echo.

streamlit run bitcoin_price_app.py

pause
