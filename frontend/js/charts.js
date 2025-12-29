// 图表实例缓存
let chartInstances = {};

// 渲染日志级别统计图表
function renderLogLevelChart(data) {
    const ctx = document.getElementById('log-level-chart').getContext('2d');
    
    // 如果图表已存在，销毁它
    if (chartInstances.logLevelChart) {
        chartInstances.logLevelChart.destroy();
    }
    
    // 准备数据
    const labels = data.map(item => item._id || 'Unknown');
    const counts = data.map(item => item.count || 0);
    
    // 创建图表
    chartInstances.logLevelChart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: labels,
            datasets: [{
                data: counts,
                backgroundColor: [
                    '#FF6384',
                    '#36A2EB',
                    '#FFCE56',
                    '#4BC0C0',
                    '#9966FF',
                    '#FF9F40'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom'
                },
                title: {
                    display: true,
                    text: '日志级别分布'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.label || '';
                            const value = context.parsed || 0;
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((value / total) * 100).toFixed(1) + '%';
                            return `${label}: ${value} (${percentage})`;
                        }
                    }
                }
            }
        }
    });
}

// 渲染日志子系统统计图表
function renderLogSubsystemChart(data) {
    const ctx = document.getElementById('log-subsystem-chart').getContext('2d');
    
    // 如果图表已存在，销毁它
    if (chartInstances.logSubsystemChart) {
        chartInstances.logSubsystemChart.destroy();
    }
    
    // 准备数据
    const labels = data.map(item => item._id || 'Unknown');
    const counts = data.map(item => item.count || 0);
    
    // 创建图表
    chartInstances.logSubsystemChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: '日志数量',
                data: counts,
                backgroundColor: '#36A2EB',
                borderColor: '#36A2EB',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                title: {
                    display: true,
                    text: '日志按子系统分布'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const value = context.parsed.y || 0;
                            return `日志数量: ${value}`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0
                    }
                }
            }
        }
    });
}

// 渲染故障类型统计图表
function renderFaultTypeChart(data) {
    const ctx = document.getElementById('fault-type-chart').getContext('2d');
    
    // 如果图表已存在，销毁它
    if (chartInstances.faultTypeChart) {
        chartInstances.faultTypeChart.destroy();
    }
    
    // 准备数据
    const labels = data.map(item => item._id || 'Unknown');
    const counts = data.map(item => item.count || 0);
    
    // 创建图表
    chartInstances.faultTypeChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: counts,
                backgroundColor: [
                    '#FF6384',
                    '#36A2EB',
                    '#FFCE56',
                    '#4BC0C0',
                    '#9966FF',
                    '#FF9F40'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom'
                },
                title: {
                    display: true,
                    text: '故障类型分布'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.label || '';
                            const value = context.parsed || 0;
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((value / total) * 100).toFixed(1) + '%';
                            return `${label}: ${value} (${percentage})`;
                        }
                    }
                }
            }
        }
    });
}

// 渲染故障子系统统计图表
function renderFaultSubsystemChart(data) {
    const ctx = document.getElementById('fault-subsystem-chart').getContext('2d');
    
    // 如果图表已存在，销毁它
    if (chartInstances.faultSubsystemChart) {
        chartInstances.faultSubsystemChart.destroy();
    }
    
    // 准备数据
    const labels = data.map(item => item._id || 'Unknown');
    const counts = data.map(item => item.count || 0);
    
    // 创建图表
    chartInstances.faultSubsystemChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: '故障数量',
                data: counts,
                backgroundColor: '#FF6384',
                borderColor: '#FF6384',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                title: {
                    display: true,
                    text: '故障按子系统分布'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const value = context.parsed.y || 0;
                            return `故障数量: ${value}`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0
                    }
                }
            }
        }
    });
}

// 初始化模拟图表
function initializeMockCharts() {
    // 模拟日志级别数据
    const mockLogsByLevel = [
        { _id: 'INFO', count: 6000 },
        { _id: 'WARN', count: 2000 },
        { _id: 'ERROR', count: 1500 },
        { _id: 'DEBUG', count: 500 }
    ];
    renderLogLevelChart(mockLogsByLevel);
    
    // 模拟日志子系统数据
    const mockLogsBySubsystem = [
        { _id: 'nova', count: 3000 },
        { _id: 'neutron', count: 2500 },
        { _id: 'cinder', count: 2000 },
        { _id: 'glance', count: 1500 },
        { _id: 'keystone', count: 1000 }
    ];
    renderLogSubsystemChart(mockLogsBySubsystem);
    
    // 模拟故障类型数据
    const mockFaultsByType = [
        { _id: '配置错误', count: 200 },
        { _id: '网络问题', count: 150 },
        { _id: '硬件故障', count: 80 },
        { _id: '软件缺陷', count: 70 }
    ];
    renderFaultTypeChart(mockFaultsByType);
    
    // 模拟故障子系统数据
    const mockFaultsBySubsystem = [
        { _id: 'neutron', count: 120 },
        { _id: 'nova', count: 100 },
        { _id: 'cinder', count: 80 },
        { _id: 'glance', count: 60 },
        { _id: 'keystone', count: 40 }
    ];
    renderFaultSubsystemChart(mockFaultsBySubsystem);
}
