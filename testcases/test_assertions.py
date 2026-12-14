import pytest
from unittest.mock import Mock

from common.assertions import AssertHelper


def test_json_field_missing():
    # 模拟接口响应
    resp = Mock()
    resp.json.return_value = {"id": 1, "name": "Tom"}

    # 断言：响应中不存在 email 字段，应该抛出 AssertionError
    with pytest.raises(AssertionError, match="响应中未包含字段 email"):
        AssertHelper.json_field(resp, "email", "tom@example.com")

def test_contains_rejects_list():
    # 模拟接口返回 JSON 数组
    resp = Mock()
    resp.json.return_value = [{"id": 1}, {"id": 2}]

    # 断言：响应不是字典，应该抛出 AssertionError
    with pytest.raises(AssertionError, match="响应数据不是 JSON 对象"):
        AssertHelper.contains(resp, "id")

def test_body_equals_rejects_list():
    # 模拟接口返回 JSON 对象
    resp = Mock()
    resp.json.return_value = {"id": 1, "name": "Tom"}

    # 预期响应体传入列表，应该抛出 AssertionError
    with pytest.raises(AssertionError, match="预期响应体必须是字典"):
        AssertHelper.body_equals(resp, [1, 2, 3])

def test_response_time_exceeded():
    # 模拟接口响应
    resp = Mock()
    resp.elapsed.total_seconds.return_value = 3

    # 响应时间为 3000ms，超过 2000ms 阈值
    with pytest.raises(AssertionError, match="响应过慢"):
        AssertHelper.response_time(resp, max_ms=2000)

def test_response_time_within_limit():
    # 模拟接口响应
    resp = Mock()
    resp.elapsed.total_seconds.return_value = 0.5

    # 响应时间为 500ms，小于 2000ms，应该正常通过
    AssertHelper.response_time(resp, max_ms=2000)

def test_invalid_json_response():
    # 模拟接口返回非 JSON 内容
    resp = Mock()
    resp.json.side_effect = ValueError("Invalid JSON")
    resp.text = "<html>Server Error</html>"

    # 预期抛出 AssertionError
    with pytest.raises(AssertionError, match="响应内容不是合法的 JSON"):
        AssertHelper.json_field(resp, "id", 1)