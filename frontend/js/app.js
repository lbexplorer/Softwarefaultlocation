// 全局应用状态
let appState = {
    currentPage: "logs",
    currentPageNum: 1,
    pageSize: 10,
    filters: {
        logs: {
            subsystem: "",
            level: "",
            message: ""
        },
        faults: {
            subsystem: "",
            message: ""
        },
        testCases: {
            message: ""
        }
    }
};

// 页面加载完成后初始化
window.addEventListener('DOMContentLoaded', async () => {
    // 初始化应用
    await initializeApp();
});

// 初始化应用
async function initializeApp() {
    try {
        console.log('开始初始化应用...');
        // 检查API健康状态
        const healthStatus = await api.healthCheck();
        console.log('API健康检查结果:', healthStatus);
        
        if (!healthStatus) {
            console.warn('API服务不可用，将使用模拟数据');
            // 使用模拟数据初始化应用
            initializeAppWithMockData();
            return;
        }

        // 加载数据概览
        await loadOverviewStats();

        // 加载统计图表
        await loadCharts();

        // 初始化数据表格
        await initializeTables();
        
        // 填充日志筛选下拉框
        await populateLogSubsystemFilter();
        await populateLogLevelFilter();

        // 绑定事件监听器
        bindEventListeners();

        console.log('应用初始化完成');
    } catch (error) {
        console.error('应用初始化失败:', error);
        // 使用模拟数据初始化应用
        initializeAppWithMockData();
    }
}

// 使用模拟数据初始化应用
function initializeAppWithMockData() {
    // 模拟数据概览
    document.getElementById('total-logs').textContent = '10,000+';
    document.getElementById('total-faults').textContent = '500+';
    document.getElementById('total-test-cases').textContent = '100+';

    // 初始化模拟图表
    initializeMockCharts();

    // 初始化模拟数据表格
    initializeMockTables();
    
    // 填充模拟日志筛选下拉框
    populateMockLogFilters();

    // 绑定事件监听器
    bindEventListeners();

    console.log('使用模拟数据初始化应用完成');
}

// 填充模拟日志筛选下拉框
function populateMockLogFilters() {
    // 模拟子系统数据
    const mockSubsystems = [
        { _id: 'Nova', count: 5000 },
        { _id: 'Cinder', count: 3000 },
        { _id: 'Neutron', count: 2000 }
    ];
    
    // 模拟日志级别数据
    const mockLevels = [
        { _id: 'DEBUG', count: 7000 },
        { _id: 'INFO', count: 2000 },
        { _id: 'WARNING', count: 800 },
        { _id: 'ERROR', count: 200 }
    ];
    
    // 填充子系统筛选
    const subsystemFilter = document.getElementById('log-subsystem-filter');
    subsystemFilter.innerHTML = '<option value="">全部</option>';
    mockSubsystems.forEach(item => {
        const option = document.createElement('option');
        option.value = item._id;
        option.textContent = `${item._id} (${item.count})`;
        subsystemFilter.appendChild(option);
    });
    
    // 填充日志级别筛选
    const levelFilter = document.getElementById('log-level-filter');
    levelFilter.innerHTML = '<option value="">全部</option>';
    mockLevels.forEach(item => {
        const option = document.createElement('option');
        option.value = item._id;
        option.textContent = `${item._id} (${item.count})`;
        levelFilter.appendChild(option);
    });
}

// 加载数据概览
async function loadOverviewStats() {
    try {
        console.log('开始加载数据概览...');
        const stats = await api.getOverviewStats();
        console.log('数据概览API返回:', stats);
        if (stats) {
            document.getElementById('total-logs').textContent = stats.total_logs;
            document.getElementById('total-faults').textContent = stats.total_faults;
            document.getElementById('total-test-cases').textContent = stats.total_test_cases;
            console.log('数据概览更新完成');
        } else {
            console.warn('数据概览API返回null或空数据');
            // 如果API返回null，使用模拟数据
            document.getElementById('total-logs').textContent = '10,000+';
            document.getElementById('total-faults').textContent = '500+';
            document.getElementById('total-test-cases').textContent = '100+';
        }
    } catch (error) {
        console.error('加载数据概览失败:', error);
        // 发生错误时使用模拟数据
        document.getElementById('total-logs').textContent = '10,000+';
        document.getElementById('total-faults').textContent = '500+';
        document.getElementById('total-test-cases').textContent = '100+';
    }
}

// 加载统计图表
async function loadCharts() {
    try {
        console.log('开始加载统计图表...');
        
        // 获取日志级别统计数据
        const logsByLevel = await api.getLogsByLevel();
        if (logsByLevel && logsByLevel.length > 0) {
            renderLogLevelChart(logsByLevel);
        } else {
            console.warn('日志级别统计数据为空');
        }
        
        // 获取日志子系统统计数据
        const logsBySubsystem = await api.getLogsBySubsystem();
        if (logsBySubsystem && logsBySubsystem.length > 0) {
            renderLogSubsystemChart(logsBySubsystem);
        } else {
            console.warn('日志子系统统计数据为空');
        }
        
        // 获取故障类型统计数据
        const faultsByType = await api.getFaultsByType();
        if (faultsByType && faultsByType.length > 0) {
            renderFaultTypeChart(faultsByType);
        } else {
            console.warn('故障类型统计数据为空');
        }
        
        // 获取故障子系统统计数据
        const faultsBySubsystem = await api.getFaultsBySubsystem();
        if (faultsBySubsystem && faultsBySubsystem.length > 0) {
            renderFaultSubsystemChart(faultsBySubsystem);
        } else {
            console.warn('故障子系统统计数据为空');
        }
        
        console.log('统计图表加载完成');
    } catch (error) {
        console.error('加载统计图表失败:', error);
        // 使用模拟数据初始化图表
        console.log('使用模拟数据初始化图表');
        initializeMockCharts();
    }
}

// 初始化数据表格
async function initializeTables() {
    // 初始化日志表格
    await loadLogs(appState.currentPageNum);

    // 初始化故障表格
    await loadFaults(appState.currentPageNum);

    // 初始化测试用例表格
    await loadTestCases(appState.currentPageNum);
}

// 填充日志子系统筛选下拉框
async function populateLogSubsystemFilter() {
    try {
        console.log('开始填充子系统筛选框...');
        const subsystems = await api.getLogsBySubsystem();
        console.log('子系统API返回数据:', subsystems);
        
        const subsystemFilter = document.getElementById('log-subsystem-filter');
        if (!subsystemFilter) {
            console.error('找不到log-subsystem-filter元素');
            return;
        }
        
        if (subsystems && subsystems.length > 0) {
            // 清除现有选项（保留"全部"）
            subsystemFilter.innerHTML = '<option value="">全部</option>';
            
            // 添加子系统选项
            subsystems.forEach(item => {
                const option = document.createElement('option');
                option.value = item._id;
                option.textContent = `${item._id} (${item.count})`;
                subsystemFilter.appendChild(option);
            });
            console.log('子系统筛选框填充完成');
        } else {
            console.warn('没有获取到子系统数据');
        }
    } catch (error) {
        console.error('加载子系统筛选选项失败:', error);
    }
}

// 填充日志级别筛选下拉框
async function populateLogLevelFilter() {
    try {
        console.log('开始填充日志级别筛选框...');
        const levels = await api.getLogsByLevel();
        console.log('日志级别API返回数据:', levels);
        
        const levelFilter = document.getElementById('log-level-filter');
        if (!levelFilter) {
            console.error('找不到log-level-filter元素');
            return;
        }
        
        if (levels && levels.length > 0) {
            // 清除现有选项（保留"全部"）
            levelFilter.innerHTML = '<option value="">全部</option>';
            
            // 添加日志级别选项
            levels.forEach(item => {
                const option = document.createElement('option');
                option.value = item._id;
                option.textContent = `${item._id} (${item.count})`;
                levelFilter.appendChild(option);
            });
            console.log('日志级别筛选框填充完成');
        } else {
            console.warn('没有获取到日志级别数据');
        }
    } catch (error) {
        console.error('加载日志级别筛选选项失败:', error);
    }
}

// 绑定事件监听器
function bindEventListeners() {
    // 标签页切换事件
    const dataTabs = document.getElementById('data-tabs');
    dataTabs.addEventListener('shown.bs.tab', (event) => {
        const target = event.target.getAttribute('id');
        switch (target) {
            case 'logs-tab':
                appState.currentPage = 'logs';
                break;
            case 'faults-tab':
                appState.currentPage = 'faults';
                break;
            case 'test-cases-tab':
                appState.currentPage = 'testCases';
                break;
        }
    });

    // 搜索和筛选事件
    // 这些事件将在tables.js中具体实现
}

// 刷新数据
async function refreshData() {
    await loadOverviewStats();
    await loadCharts();
    await refreshCurrentTable();
}

// 刷新当前表格
async function refreshCurrentTable() {
    switch (appState.currentPage) {
        case 'logs':
            await loadLogs(appState.currentPageNum);
            break;
        case 'faults':
            await loadFaults(appState.currentPageNum);
            break;
        case 'testCases':
            await loadTestCases(appState.currentPageNum);
            break;
    }
}

// 打开添加数据模态框
function openAddDataModal(type) {
    // 设置当前操作类型
    appState.currentOperation = {
        type: 'add',
        dataType: type
    };

    // 生成表单
    generateAddDataForm(type);

    // 显示模态框
    const modal = new bootstrap.Modal(document.getElementById('add-data-modal'));
    modal.show();
}

// 打开编辑数据模态框
function openEditDataModal(type, id) {
    // 设置当前操作类型
    appState.currentOperation = {
        type: 'edit',
        dataType: type,
        id: id
    };

    // 生成表单
    generateEditDataForm(type, id);

    // 显示模态框
    const modal = new bootstrap.Modal(document.getElementById('edit-data-modal'));
    modal.show();
}

// 打开查看数据模态框
function openViewDataModal(type, id) {
    // 设置当前操作类型
    appState.currentOperation = {
        type: 'view',
        dataType: type,
        id: id
    };

    // 生成详情
    generateViewDataContent(type, id);

    // 显示模态框
    const modal = new bootstrap.Modal(document.getElementById('view-data-modal'));
    modal.show();
}

// 删除数据
async function deleteData(type, id) {
    if (confirm('确定要删除这条数据吗？')) {
        try {
            let result;
            switch (type) {
                case 'log':
                    result = await api.deleteLogEntry(id);
                    break;
                case 'fault':
                    result = await api.deleteFaultSummary(id);
                    break;
                case 'testCase':
                    result = await api.deleteTestCase(id);
                    break;
            }

            if (result && result.success) {
                alert('数据删除成功');
                await refreshData();
            } else {
                alert('数据删除失败');
            }
        } catch (error) {
            console.error('删除数据失败:', error);
            alert('数据删除失败');
        }
    }
}

// 保存新数据
async function saveNewData() {
    try {
        const formData = getFormData('add-data-form');
        let result;

        switch (appState.currentOperation.dataType) {
            case 'log':
                result = await api.createLogEntry(formData);
                break;
            case 'fault':
                result = await api.createFaultSummary(formData);
                break;
            case 'testCase':
                result = await api.createTestCase(formData);
                break;
        }

        if (result) {
            alert('数据添加成功');
            // 关闭模态框
            const modal = bootstrap.Modal.getInstance(document.getElementById('add-data-modal'));
            modal.hide();
            // 刷新数据
            await refreshData();
        } else {
            alert('数据添加失败');
        }
    } catch (error) {
        console.error('保存新数据失败:', error);
        alert('数据添加失败');
    }
}

// 更新数据
async function updateData() {
    try {
        const formData = getFormData('edit-data-form');
        let result;

        switch (appState.currentOperation.dataType) {
            case 'log':
                result = await api.updateLogEntry(appState.currentOperation.id, formData);
                break;
            case 'fault':
                result = await api.updateFaultSummary(appState.currentOperation.id, formData);
                break;
            case 'testCase':
                result = await api.updateTestCase(appState.currentOperation.id, formData);
                break;
        }

        if (result && result.success) {
            alert('数据更新成功');
            // 关闭模态框
            const modal = bootstrap.Modal.getInstance(document.getElementById('edit-data-modal'));
            modal.hide();
            // 刷新数据
            await refreshData();
        } else {
            alert('数据更新失败');
        }
    } catch (error) {
        console.error('更新数据失败:', error);
        alert('数据更新失败');
    }
}

// 获取表单数据
function getFormData(formId) {
    const form = document.getElementById(formId);
    const formData = new FormData(form);
    const data = {};

    for (const [key, value] of formData.entries()) {
        data[key] = value;
    }

    return data;
}

// 搜索日志
function searchLogs() {
    appState.filters.logs.subsystem = document.getElementById('log-subsystem-filter').value;
    appState.filters.logs.level = document.getElementById('log-level-filter').value;
    appState.filters.logs.message = document.getElementById('log-search').value;
    appState.currentPageNum = 1;
    loadLogs(1);
}

// 重置日志筛选
function resetLogFilters() {
    document.getElementById('log-subsystem-filter').value = '';
    document.getElementById('log-level-filter').value = '';
    document.getElementById('log-search').value = '';
    appState.filters.logs = {
        subsystem: '',
        level: '',
        message: ''
    };
    appState.currentPageNum = 1;
    loadLogs(1);
}

// 搜索故障
function searchFaults() {
    appState.filters.faults.subsystem = document.getElementById('fault-subsystem-filter').value;
    appState.filters.faults.message = document.getElementById('fault-search').value;
    appState.currentPageNum = 1;
    loadFaults(1);
}

// 重置故障筛选
function resetFaultFilters() {
    document.getElementById('fault-subsystem-filter').value = '';
    document.getElementById('fault-search').value = '';
    appState.filters.faults = {
        subsystem: '',
        message: ''
    };
    appState.currentPageNum = 1;
    loadFaults(1);
}

// 搜索测试用例
function searchTestCases() {
    appState.filters.testCases.message = document.getElementById('test-case-search').value;
    appState.currentPageNum = 1;
    loadTestCases(1);
}

// 重置测试用例筛选
function resetTestCaseFilters() {
    document.getElementById('test-case-search').value = '';
    appState.filters.testCases = {
        message: ''
    };
    appState.currentPageNum = 1;
    loadTestCases(1);
}

// 将关键函数暴露给全局window对象
window.saveNewData = saveNewData;
window.updateData = updateData;
window.deleteData = deleteData;
window.searchLogs = searchLogs;
window.resetLogFilters = resetLogFilters;
window.searchFaults = searchFaults;
window.resetFaultFilters = resetFaultFilters;
window.searchTestCases = searchTestCases;
window.resetTestCaseFilters = resetTestCaseFilters;
window.openAddDataModal = openAddDataModal;
window.openEditDataModal = openEditDataModal;
window.openViewDataModal = openViewDataModal;
