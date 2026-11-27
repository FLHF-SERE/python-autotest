"""接口自动化测试示例：JSONPlaceholder 公开 API

测什么：一个「文章」接口的增删改查
怎么跑：python -m pytest test_posts_api.py -v
"""
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def session():
    """整个模块共用一个会话，减少重复建连。"""
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


class TestGetPost:
    """查询类接口"""

    def test_get_post_by_id(self, session):
        """正常场景：查一条存在的文章，状态码和字段都要对。"""
        resp = session.get(f"{BASE_URL}/posts/1", timeout=10)

        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == 1
        # 字段完整性：三个必填字段都不能缺
        assert "title" in data
        assert "body" in data
        assert "userId" in data

    def test_get_post_not_found(self, session):
        """异常场景：查不存在的 id，应该是 404 而不是 200。"""
        resp = session.get(f"{BASE_URL}/posts/999999", timeout=10)
        assert resp.status_code == 404

    @pytest.mark.parametrize("post_id", [1, 2, 3, 50])
    def test_get_multiple_ids(self, session, post_id):
        """参数化：批量验证多个 id 都能正常返回，且 id 回显一致。"""
        resp = session.get(f"{BASE_URL}/posts/{post_id}", timeout=10)
        assert resp.status_code == 200
        assert resp.json()["id"] == post_id


class TestCreatePost:
    """新增类接口"""

    def test_create_post_success(self, session):
        """正常场景：提交一条新文章，返回 201 且数据被回显。"""
        payload = {"title": "测试文章", "body": "内容", "userId": 1}
        resp = session.post(f"{BASE_URL}/posts", json=payload, timeout=10)

        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == payload["title"]
        assert data["userId"] == payload["userId"]

    def test_create_post_missing_field(self, session):
        """异常场景：缺字段时的行为要记录清楚（这是缺陷发现的入口）。"""
        payload = {"title": "只有标题"}
        resp = session.post(f"{BASE_URL}/posts", json=payload, timeout=10)

        # 注意：该公开接口不做字段校验，缺字段也会返回 201
        # 真实项目里这是要提 bug 的点，这里用断言把"当前行为"固定下来
        assert resp.status_code == 201
        data = resp.json()
        assert "body" not in data or data.get("body") is None


class TestDeletePost:
    """删除类接口"""

    def test_delete_post(self, session):
        """正常场景：删除一条文章返回 200。"""
        resp = session.delete(f"{BASE_URL}/posts/1", timeout=10)
        assert resp.status_code == 200
