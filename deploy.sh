#!/bin/bash

echo "=== 软件故障定位数据管理系统部署脚本 ==="
echo ""

echo "1. 启动所有服务"
echo "2. 停止所有服务"
echo "3. 重启所有服务"
echo "4. 查看服务状态"
echo "5. 退出"
echo ""

read -p "请选择操作 (1-5): " choice

echo ""

case $choice in
    1)
        echo "正在启动所有服务..."
        docker-compose up -d
        echo ""
        echo "服务已启动！"
        echo "前端地址: http://localhost:8080"
        echo "后端API: http://localhost:5000/api"
        echo "MongoDB: localhost:27017"
        ;;
    2)
        echo "正在停止所有服务..."
        docker-compose down
        echo ""
        echo "服务已停止！"
        ;;
    3)
        echo "正在重启所有服务..."
        docker-compose down
        docker-compose up -d
        echo ""
        echo "服务已重启！"
        echo "前端地址: http://localhost:8080"
        echo "后端API: http://localhost:5000/api"
        echo "MongoDB: localhost:27017"
        ;;
    4)
        echo "查看服务状态..."
        docker-compose ps
        ;;
    5)
        echo "退出脚本"
        exit 0
        ;;
    *)
        echo "无效的选择，请重新运行脚本！"
        exit 1
        ;;
esac

echo ""
echo "操作完成！"