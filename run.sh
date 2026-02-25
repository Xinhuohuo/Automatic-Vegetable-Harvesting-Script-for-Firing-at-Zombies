#!/bin/bash

# 向僵尸开炮自动化脚本 - 快速启动脚本

echo "======================================"
echo "向僵尸开炮自动化脚本"
echo "======================================"
echo ""

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python3，请先安装 Python 3.8+"
    exit 1
fi

# 检查是否已安装依赖
echo "检查依赖..."
if ! python3 -c "import playwright" 2>/dev/null; then
    echo "未检测到 Playwright，正在安装依赖..."
    pip3 install -r requirements.txt

    if [ $? -ne 0 ]; then
        echo "错误: 依赖安装失败"
        exit 1
    fi

    echo "正在安装 Playwright 浏览器..."
    playwright install chromium

    if [ $? -ne 0 ]; then
        echo "错误: Playwright 浏览器安装失败"
        exit 1
    fi
fi

# 创建必要的目录
mkdir -p logs
mkdir -p screenshots

echo "依赖检查完成"
echo ""
echo "启动自动化脚本..."
echo ""

# 运行脚本
python3 main.py
