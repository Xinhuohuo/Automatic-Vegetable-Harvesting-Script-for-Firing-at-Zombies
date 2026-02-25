@echo off
chcp 65001 >nul
echo ======================================
echo 向僵尸开炮自动化脚本
echo ======================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到 Python，请先安装 Python 3.8+
    pause
    exit /b 1
)

REM 检查是否已安装依赖
echo 检查依赖...
python -c "import playwright" >nul 2>&1
if %errorlevel% neq 0 (
    echo 未检测到 Playwright，正在安装依赖...
    pip install -r requirements.txt

    if %errorlevel% neq 0 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )

    echo 正在安装 Playwright 浏览器...
    playwright install chromium

    if %errorlevel% neq 0 (
        echo 错误: Playwright 浏览器安装失败
        pause
        exit /b 1
    )
)

REM 创建必要的目录
if not exist logs mkdir logs
if not exist screenshots mkdir screenshots

echo 依赖检查完成
echo.
echo 启动自动化脚本...
echo.

REM 运行脚本
python main.py

pause
