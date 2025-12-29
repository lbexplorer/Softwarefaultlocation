Write-Host "=== 软件故障定位数据管理系统部署脚本 ===" -ForegroundColor Cyan
Write-Host ""

Write-Host "1. 启动所有服务" -ForegroundColor Green
Write-Host "2. 停止所有服务" -ForegroundColor Green
Write-Host "3. 重启所有服务" -ForegroundColor Green
Write-Host "4. 查看服务状态" -ForegroundColor Green
Write-Host "5. 退出" -ForegroundColor Green
Write-Host ""

$choice = Read-Host "请选择操作 (1-5)"

Write-Host ""

switch ($choice) {
    1 {
        Write-Host "正在启动所有服务..." -ForegroundColor Yellow
        docker-compose up -d
        Write-Host "" -ForegroundColor Yellow
        Write-Host "服务已启动！" -ForegroundColor Green
        Write-Host "前端地址: http://localhost:8080" -ForegroundColor Blue
        Write-Host "后端API: http://localhost:5000/api" -ForegroundColor Blue
        Write-Host "MongoDB: localhost:27017" -ForegroundColor Blue
    }
    2 {
        Write-Host "正在停止所有服务..." -ForegroundColor Yellow
        docker-compose down
        Write-Host "" -ForegroundColor Yellow
        Write-Host "服务已停止！" -ForegroundColor Green
    }
    3 {
        Write-Host "正在重启所有服务..." -ForegroundColor Yellow
        docker-compose down
        docker-compose up -d
        Write-Host "" -ForegroundColor Yellow
        Write-Host "服务已重启！" -ForegroundColor Green
        Write-Host "前端地址: http://localhost:8080" -ForegroundColor Blue
        Write-Host "后端API: http://localhost:5000/api" -ForegroundColor Blue
        Write-Host "MongoDB: localhost:27017" -ForegroundColor Blue
    }
    4 {
        Write-Host "查看服务状态..." -ForegroundColor Yellow
        docker-compose ps
    }
    5 {
        Write-Host "退出脚本" -ForegroundColor Green
        exit 0
    }
    default {
        Write-Host "无效的选择，请重新运行脚本！" -ForegroundColor Red
        exit 1
    }
}

Write-Host "" -ForegroundColor Yellow
Write-Host "操作完成！" -ForegroundColor Green