# 路由初始化文件
from .test_cases_routes import router as test_cases_router
from .fault_summaries_routes import router as fault_summaries_router
from .log_entries_routes import router as log_entries_router
from .stats_routes import router as stats_router
from .mcp_routes import router as mcp_router

# 导出所有路由
alldocs = [
    test_cases_router,
    fault_summaries_router,
    log_entries_router,
    stats_router,
    mcp_router
]
