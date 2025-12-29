// 模态框相关功能

// 生成添加数据表单
function generateAddDataForm(type) {
    const container = document.getElementById('add-data-form-container');
    let formHTML = '<form id="add-data-form">';

    switch (type) {
        case 'log':
            formHTML += `
                <div class="mb-3">
                    <label for="log-timestamp" class="form-label">时间戳</label>
                    <input type="datetime-local" class="form-control" id="log-timestamp" name="timestamp" required>
                </div>
                <div class="mb-3">
                    <label for="log-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="log-subsystem" name="subsystem" required>
                </div>
                <div class="mb-3">
                    <label for="log-test-case" class="form-label">测试用例</label>
                    <input type="text" class="form-control" id="log-test-case" name="test_case" required>
                </div>
                <div class="mb-3">
                    <label for="log-level" class="form-label">日志级别</label>
                    <select class="form-select" id="log-level" name="log_level" required>
                        <option value="INFO">INFO</option>
                        <option value="WARN">WARN</option>
                        <option value="ERROR">ERROR</option>
                        <option value="DEBUG">DEBUG</option>
                        <option value="TRACE">TRACE</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label for="log-message" class="form-label">日志内容</label>
                    <textarea class="form-control" id="log-message" name="message" rows="5" required></textarea>
                </div>
            `;
            break;
        case 'fault':
            formHTML += `
                <div class="mb-3">
                    <label for="fault-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="fault-subsystem" name="subsystem" required>
                </div>
                <div class="mb-3">
                    <label for="fault-test-case" class="form-label">测试用例</label>
                    <input type="text" class="form-control" id="fault-test-case" name="test_case" required>
                </div>
                <div class="mb-3">
                    <label for="fault-type" class="form-label">故障类型</label>
                    <input type="text" class="form-control" id="fault-type" name="fault_type" required>
                </div>
                <div class="mb-3">
                    <label for="fault-description" class="form-label">故障描述</label>
                    <textarea class="form-control" id="fault-description" name="description" rows="5" required></textarea>
                </div>
                <div class="mb-3">
                    <label for="fault-severity" class="form-label">严重程度</label>
                    <select class="form-select" id="fault-severity" name="severity">
                        <option value="低">低</option>
                        <option value="中">中</option>
                        <option value="高">高</option>
                    </select>
                </div>
            `;
            break;
        case 'testCase':
            formHTML += `
                <div class="mb-3">
                    <label for="test-case-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="test-case-subsystem" name="subsystem" required>
                </div>
                <div class="mb-3">
                    <label for="test-case-name" class="form-label">测试用例名称</label>
                    <input type="text" class="form-control" id="test-case-name" name="test_case_name" required>
                </div>
                <div class="mb-3">
                    <label for="test-case-description" class="form-label">测试用例描述</label>
                    <textarea class="form-control" id="test-case-description" name="description" rows="3"></textarea>
                </div>
                <div class="mb-3">
                    <label for="test-case-result" class="form-label">测试结果</label>
                    <select class="form-select" id="test-case-result" name="result" required>
                        <option value="PASS">PASS</option>
                        <option value="FAIL">FAIL</option>
                        <option value="SKIP">SKIP</option>
                    </select>
                </div>
            `;
            break;
    }

    formHTML += '</form>';
    container.innerHTML = formHTML;
}

// 生成编辑数据表单
async function generateEditDataForm(type, id) {
    const container = document.getElementById('edit-data-form-container');
    let data = null;

    // 获取数据详情
    switch (type) {
        case 'log':
            data = await api.getLogEntry(id);
            break;
        case 'fault':
            data = await api.getFaultSummary(id);
            break;
        case 'testCase':
            data = await api.getTestCase(id);
            break;
    }

    if (!data) {
        container.innerHTML = '<div class="alert alert-danger">获取数据失败，请稍后重试</div>';
        return;
    }

    let formHTML = '<form id="edit-data-form">';

    switch (type) {
        case 'log':
            formHTML += `
                <div class="mb-3">
                    <label for="edit-log-id" class="form-label">ID</label>
                    <input type="text" class="form-control" id="edit-log-id" name="id" value="${data._id}" readonly>
                </div>
                <div class="mb-3">
                    <label for="edit-log-timestamp" class="form-label">时间戳</label>
                    <input type="datetime-local" class="form-control" id="edit-log-timestamp" name="timestamp" value="${data.timestamp ? new Date(data.timestamp).toISOString().slice(0, 16) : ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-log-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="edit-log-subsystem" name="subsystem" value="${data.subsystem || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-log-test-case" class="form-label">测试用例</label>
                    <input type="text" class="form-control" id="edit-log-test-case" name="test_case" value="${data.test_case || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-log-level" class="form-label">日志级别</label>
                    <select class="form-select" id="edit-log-level" name="log_level" required>
                        <option value="INFO" ${data.log_level === 'INFO' ? 'selected' : ''}>INFO</option>
                        <option value="WARN" ${data.log_level === 'WARN' ? 'selected' : ''}>WARN</option>
                        <option value="ERROR" ${data.log_level === 'ERROR' ? 'selected' : ''}>ERROR</option>
                        <option value="DEBUG" ${data.log_level === 'DEBUG' ? 'selected' : ''}>DEBUG</option>
                        <option value="TRACE" ${data.log_level === 'TRACE' ? 'selected' : ''}>TRACE</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label for="edit-log-message" class="form-label">日志内容</label>
                    <textarea class="form-control" id="edit-log-message" name="message" rows="5" required>${data.message || ''}</textarea>
                </div>
            `;
            break;
        case 'fault':
            formHTML += `
                <div class="mb-3">
                    <label for="edit-fault-id" class="form-label">ID</label>
                    <input type="text" class="form-control" id="edit-fault-id" name="id" value="${data._id}" readonly>
                </div>
                <div class="mb-3">
                    <label for="edit-fault-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="edit-fault-subsystem" name="subsystem" value="${data.subsystem || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-fault-test-case" class="form-label">测试用例</label>
                    <input type="text" class="form-control" id="edit-fault-test-case" name="test_case" value="${data.test_case || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-fault-type" class="form-label">故障类型</label>
                    <input type="text" class="form-control" id="edit-fault-type" name="fault_type" value="${data.fault_type || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-fault-description" class="form-label">故障描述</label>
                    <textarea class="form-control" id="edit-fault-description" name="description" rows="5" required>${data.description || ''}</textarea>
                </div>
                <div class="mb-3">
                    <label for="edit-fault-severity" class="form-label">严重程度</label>
                    <select class="form-select" id="edit-fault-severity" name="severity">
                        <option value="低" ${data.severity === '低' ? 'selected' : ''}>低</option>
                        <option value="中" ${data.severity === '中' ? 'selected' : ''}>中</option>
                        <option value="高" ${data.severity === '高' ? 'selected' : ''}>高</option>
                    </select>
                </div>
            `;
            break;
        case 'testCase':
            formHTML += `
                <div class="mb-3">
                    <label for="edit-test-case-id" class="form-label">ID</label>
                    <input type="text" class="form-control" id="edit-test-case-id" name="id" value="${data._id}" readonly>
                </div>
                <div class="mb-3">
                    <label for="edit-test-case-subsystem" class="form-label">子系统</label>
                    <input type="text" class="form-control" id="edit-test-case-subsystem" name="subsystem" value="${data.subsystem || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-test-case-name" class="form-label">测试用例名称</label>
                    <input type="text" class="form-control" id="edit-test-case-name" name="test_case_name" value="${data.test_case_name || ''}" required>
                </div>
                <div class="mb-3">
                    <label for="edit-test-case-description" class="form-label">测试用例描述</label>
                    <textarea class="form-control" id="edit-test-case-description" name="description" rows="3">${data.description || ''}</textarea>
                </div>
                <div class="mb-3">
                    <label for="edit-test-case-result" class="form-label">测试结果</label>
                    <select class="form-select" id="edit-test-case-result" name="result" required>
                        <option value="PASS" ${data.result === 'PASS' ? 'selected' : ''}>PASS</option>
                        <option value="FAIL" ${data.result === 'FAIL' ? 'selected' : ''}>FAIL</option>
                        <option value="SKIP" ${data.result === 'SKIP' ? 'selected' : ''}>SKIP</option>
                    </select>
                </div>
            `;
            break;
    }

    formHTML += '</form>';
    container.innerHTML = formHTML;
}

// 生成查看数据内容
async function generateViewDataContent(type, id) {
    const container = document.getElementById('view-data-content');
    let data = null;

    // 获取数据详情
    switch (type) {
        case 'log':
            data = await api.getLogEntry(id);
            break;
        case 'fault':
            data = await api.getFaultSummary(id);
            break;
        case 'testCase':
            data = await api.getTestCase(id);
            break;
    }

    if (!data) {
        container.innerHTML = '<div class="alert alert-danger">获取数据失败，请稍后重试</div>';
        return;
    }

    let contentHTML = '<div class="view-data-container">';

    switch (type) {
        case 'log':
            contentHTML += `
                <h5 class="mb-4">日志详情</h5>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>ID:</strong></div>
                    <div class="col-md-9">${data._id || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>时间戳:</strong></div>
                    <div class="col-md-9">${data.timestamp || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>子系统:</strong></div>
                    <div class="col-md-9">${data.subsystem || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>测试用例:</strong></div>
                    <div class="col-md-9">${data.test_case || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>日志级别:</strong></div>
                    <div class="col-md-9">${data.log_level || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>日志内容:</strong></div>
                    <div class="col-md-9"><pre class="bg-light p-3 rounded">${data.message || ''}</pre></div>
                </div>
            `;
            break;
        case 'fault':
            contentHTML += `
                <h5 class="mb-4">故障详情</h5>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>ID:</strong></div>
                    <div class="col-md-9">${data._id || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>子系统:</strong></div>
                    <div class="col-md-9">${data.subsystem || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>测试用例:</strong></div>
                    <div class="col-md-9">${data.test_case || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>故障类型:</strong></div>
                    <div class="col-md-9">${data.fault_type || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>严重程度:</strong></div>
                    <div class="col-md-9">${data.severity || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>故障描述:</strong></div>
                    <div class="col-md-9"><pre class="bg-light p-3 rounded">${data.description || ''}</pre></div>
                </div>
            `;
            break;
        case 'testCase':
            contentHTML += `
                <h5 class="mb-4">测试用例详情</h5>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>ID:</strong></div>
                    <div class="col-md-9">${data._id || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>子系统:</strong></div>
                    <div class="col-md-9">${data.subsystem || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>测试用例名称:</strong></div>
                    <div class="col-md-9">${data.test_case_name || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>测试结果:</strong></div>
                    <div class="col-md-9">${data.result || ''}</div>
                </div>
                <div class="row mb-3">
                    <div class="col-md-3"><strong>测试用例描述:</strong></div>
                    <div class="col-md-9"><pre class="bg-light p-3 rounded">${data.description || ''}</pre></div>
                </div>
            `;
            break;
    }

    contentHTML += '</div>';
    container.innerHTML = contentHTML;
}

// 导出函数供其他模块使用
window.generateAddDataForm = generateAddDataForm;
window.generateEditDataForm = generateEditDataForm;
window.generateViewDataContent = generateViewDataContent;