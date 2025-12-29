// API配置
const API_BASE_URL = 'http://127.0.0.1:5000/api';

// 辅助函数：将参数对象转换为URL查询字符串
function objectToQueryString(params) {
    const queryString = Object.entries(params)
        .filter(([key, value]) => value !== '' && value !== null && value !== undefined)
        .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(value)}`)
        .join('&');
    return queryString ? `?${queryString}` : '';
}

// 辅助函数：发送fetch请求
async function fetchApi(url, options = {}) {
    try {
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('API请求失败:', error);
        return null;
    }
}

// API请求封装
const api = {
    // 获取健康状态
    healthCheck: async () => {
        return await fetchApi(`${API_BASE_URL}/health`);
    },

    // 获取数据概览
    getOverviewStats: async () => {
        return await fetchApi(`${API_BASE_URL}/stats/overview`);
    },

    // 获取日志条目
    getLogEntries: async (page = 1, limit = 10, filters = {}) => {
        const queryString = objectToQueryString({ page, limit, ...filters });
        const result = await fetchApi(`${API_BASE_URL}/log_entries${queryString}`);
        return result || { data: [], total: 0, page: 1, limit: 10 };
    },

    // 获取单个日志条目
    getLogEntry: async (id) => {
        return await fetchApi(`${API_BASE_URL}/log_entries/${id}`);
    },

    // 创建日志条目
    createLogEntry: async (data) => {
        return await fetchApi(`${API_BASE_URL}/log_entries`, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    // 更新日志条目
    updateLogEntry: async (id, data) => {
        return await fetchApi(`${API_BASE_URL}/log_entries/${id}`, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },

    // 删除日志条目
    deleteLogEntry: async (id) => {
        return await fetchApi(`${API_BASE_URL}/log_entries/${id}`, {
            method: 'DELETE'
        });
    },

    // 获取故障摘要
    getFaultSummaries: async (page = 1, limit = 10, filters = {}) => {
        const queryString = objectToQueryString({ page, limit, ...filters });
        const result = await fetchApi(`${API_BASE_URL}/fault_summaries${queryString}`);
        return result || { data: [], total: 0, page: 1, limit: 10 };
    },

    // 获取单个故障摘要
    getFaultSummary: async (id) => {
        return await fetchApi(`${API_BASE_URL}/fault_summaries/${id}`);
    },

    // 创建故障摘要
    createFaultSummary: async (data) => {
        return await fetchApi(`${API_BASE_URL}/fault_summaries`, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    // 更新故障摘要
    updateFaultSummary: async (id, data) => {
        return await fetchApi(`${API_BASE_URL}/fault_summaries/${id}`, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },

    // 删除故障摘要
    deleteFaultSummary: async (id) => {
        return await fetchApi(`${API_BASE_URL}/fault_summaries/${id}`, {
            method: 'DELETE'
        });
    },

    // 获取测试用例
    getTestCases: async (page = 1, limit = 10, filters = {}) => {
        const queryString = objectToQueryString({ page, limit, ...filters });
        const result = await fetchApi(`${API_BASE_URL}/test_cases${queryString}`);
        return result || { data: [], total: 0, page: 1, limit: 10 };
    },

    // 获取单个测试用例
    getTestCase: async (id) => {
        return await fetchApi(`${API_BASE_URL}/test_cases/${id}`);
    },

    // 创建测试用例
    createTestCase: async (data) => {
        return await fetchApi(`${API_BASE_URL}/test_cases`, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    // 更新测试用例
    updateTestCase: async (id, data) => {
        return await fetchApi(`${API_BASE_URL}/test_cases/${id}`, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },

    // 删除测试用例
    deleteTestCase: async (id) => {
        return await fetchApi(`${API_BASE_URL}/test_cases/${id}`, {
            method: 'DELETE'
        });
    },

    // 统计API
    getLogsByLevel: async () => {
        const result = await fetchApi(`${API_BASE_URL}/stats/logs/by_level`);
        return result || [];
    },
    getLogsBySubsystem: async () => {
        const result = await fetchApi(`${API_BASE_URL}/stats/logs/by_subsystem`);
        return result || [];
    },
    getFaultsByType: async () => {
        return await fetchApi(`${API_BASE_URL}/stats/faults/by_type`);
    },
    getFaultsBySubsystem: async () => {
        return await fetchApi(`${API_BASE_URL}/stats/faults/by_subsystem`);
    }
};

// 将api对象暴露给全局window对象
window.api = api;
