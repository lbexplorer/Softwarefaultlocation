// 表格数据加载与渲染

// 加载日志数据
async function loadLogs(pageNum) {
    try {
        const filters = appState.filters.logs;
        const response = await api.getLogEntries(pageNum, appState.pageSize, filters);
        renderLogsTable(response.data);
        renderPagination('logs', response.total, pageNum);
    } catch (error) {
        console.error('加载日志数据失败:', error);
        // 显示错误信息
        document.getElementById('logs-table-body').innerHTML = '<tr><td colspan="7" class="text-center text-danger">加载数据失败，请稍后重试</td></tr>';
    }
}

// 渲染日志表格
function renderLogsTable(data) {
    const tbody = document.getElementById('logs-table-body');
    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">暂无数据</td></tr>';
        return;
    }

    tbody.innerHTML = data.map(log => `
        <tr>
            <td>${log._id || ''}</td>
            <td>${log.timestamp || ''}</td>
            <td>${log.subsystem || ''}</td>
            <td>${log.test_case || ''}</td>
            <td>${log.log_level || ''}</td>
            <td style="max-width: 300px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${log.message || ''}</td>
            <td>
                <button class="btn btn-sm btn-primary me-1" onclick="openViewDataModal('log', '${log._id}')">查看</button>
                <button class="btn btn-sm btn-warning me-1" onclick="openEditDataModal('log', '${log._id}')">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="deleteData('log', '${log._id}')">删除</button>
            </td>
        </tr>
    `).join('');
}

// 加载故障数据
async function loadFaults(pageNum) {
    try {
        const filters = appState.filters.faults;
        const response = await api.getFaultSummaries(pageNum, appState.pageSize, filters);
        renderFaultsTable(response.data);
        renderPagination('faults', response.total, pageNum);
    } catch (error) {
        console.error('加载故障数据失败:', error);
        // 显示错误信息
        document.getElementById('faults-table-body').innerHTML = '<tr><td colspan="6" class="text-center text-danger">加载数据失败，请稍后重试</td></tr>';
    }
}

// 渲染故障表格
function renderFaultsTable(data) {
    const tbody = document.getElementById('faults-table-body');
    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center">暂无数据</td></tr>';
        return;
    }

    tbody.innerHTML = data.map(fault => `
        <tr>
            <td>${fault._id || ''}</td>
            <td>${fault.subsystem || ''}</td>
            <td>${fault.test_case || ''}</td>
            <td>${fault.fault_type || ''}</td>
            <td style="max-width: 300px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${fault.description || ''}</td>
            <td>
                <button class="btn btn-sm btn-primary me-1" onclick="openViewDataModal('fault', '${fault._id}')">查看</button>
                <button class="btn btn-sm btn-warning me-1" onclick="openEditDataModal('fault', '${fault._id}')">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="deleteData('fault', '${fault._id}')">删除</button>
            </td>
        </tr>
    `).join('');
}

// 加载测试用例数据
async function loadTestCases(pageNum) {
    try {
        const filters = appState.filters.testCases;
        const response = await api.getTestCases(pageNum, appState.pageSize, filters);
        renderTestCasesTable(response.data);
        renderPagination('test-cases', response.total, pageNum);
    } catch (error) {
        console.error('加载测试用例数据失败:', error);
        // 显示错误信息
        document.getElementById('test-cases-table-body').innerHTML = '<tr><td colspan="5" class="text-center text-danger">加载数据失败，请稍后重试</td></tr>';
    }
}

// 渲染测试用例表格
function renderTestCasesTable(data) {
    const tbody = document.getElementById('test-cases-table-body');
    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">暂无数据</td></tr>';
        return;
    }

    tbody.innerHTML = data.map(testCase => `
        <tr>
            <td>${testCase._id || ''}</td>
            <td>${testCase.subsystem || ''}</td>
            <td>${testCase.test_case_name || ''}</td>
            <td>${testCase.result || ''}</td>
            <td>
                <button class="btn btn-sm btn-primary me-1" onclick="openViewDataModal('testCase', '${testCase._id}')">查看</button>
                <button class="btn btn-sm btn-warning me-1" onclick="openEditDataModal('testCase', '${testCase._id}')">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="deleteData('testCase', '${testCase._id}')">删除</button>
            </td>
        </tr>
    `).join('');
}

// 渲染分页控件
function renderPagination(type, total, currentPage) {
    const paginationContainer = document.getElementById(`${type}-pagination`);
    const totalPages = Math.ceil(total / appState.pageSize);
    let paginationHTML = '';

    // 首页按钮
    paginationHTML += `<li class="page-item ${currentPage === 1 ? 'disabled' : ''}"><a class="page-link" href="#" onclick="changePage('${type}', 1)">首页</a></li>`;

    // 上一页按钮
    paginationHTML += `<li class="page-item ${currentPage === 1 ? 'disabled' : ''}"><a class="page-link" href="#" onclick="changePage('${type}', ${currentPage - 1})">&laquo;</a></li>`;

    // 页码按钮
    const startPage = Math.max(1, currentPage - 2);
    const endPage = Math.min(totalPages, currentPage + 2);

    if (startPage > 1) {
        paginationHTML += `<li class="page-item disabled"><a class="page-link" href="#">...</a></li>`;
    }

    for (let i = startPage; i <= endPage; i++) {
        paginationHTML += `<li class="page-item ${i === currentPage ? 'active' : ''}"><a class="page-link" href="#" onclick="changePage('${type}', ${i})">${i}</a></li>`;
    }

    if (endPage < totalPages) {
        paginationHTML += `<li class="page-item disabled"><a class="page-link" href="#">...</a></li>`;
    }

    // 下一页按钮
    paginationHTML += `<li class="page-item ${currentPage === totalPages ? 'disabled' : ''}"><a class="page-link" href="#" onclick="changePage('${type}', ${currentPage + 1})">&raquo;</a></li>`;

    // 末页按钮
    paginationHTML += `<li class="page-item ${currentPage === totalPages ? 'disabled' : ''}"><a class="page-link" href="#" onclick="changePage('${type}', ${totalPages})")">末页</a></li>`;

    paginationContainer.innerHTML = paginationHTML;
}

// 切换页码
function changePage(type, pageNum) {
    appState.currentPageNum = pageNum;
    
    switch (type) {
        case 'logs':
            loadLogs(pageNum);
            break;
        case 'faults':
            loadFaults(pageNum);
            break;
        case 'test-cases':
            loadTestCases(pageNum);
            break;
    }
}

// 导出函数供其他模块使用
window.loadLogs = loadLogs;
window.loadFaults = loadFaults;
window.loadTestCases = loadTestCases;
window.changePage = changePage;