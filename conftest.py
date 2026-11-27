"""pytest 全局配置：命令行默认参数、报告输出。"""
import pytest


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "slow: 标记较慢的用例，可用 -m 'not slow' 跳过"
    )


@pytest.fixture(scope="session")
def base_url():
    """接口根地址，方便后续换环境。"""
    return "https://jsonplaceholder.typicode.com"
