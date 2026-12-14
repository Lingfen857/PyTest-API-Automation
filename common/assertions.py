"""断言封装层：所有断言都包裹在 Allure step 中，失败时能清晰定位。"""
import allure


class AssertHelper:
    @staticmethod
    def status_code(resp, expected: int):
        with allure.step(f"断言状态码 == {expected}"):
            assert resp.status_code == expected, (
                f"期望状态码 {expected}，实际 {resp.status_code}"
            )

    @staticmethod
    def json_field(resp, field: str, expected):
        with allure.step(f"断言字段 {field} == {expected!r}"):
            data = AssertHelper._get_json(resp)

            assert isinstance(data, dict), (
                f"响应数据不是 JSON 对象，实际类型：{type(data).__name__}"
            )
            assert field in data, f"响应中未包含字段 {field}"

            actual = data[field]
            assert actual == expected, (
                f"字段 {field} 期望 {expected!r}，实际 {actual!r}"
            )

    @staticmethod
    def contains(resp, key: str):
        with allure.step(f"断言响应包含字段 {key}"):
            data = AssertHelper._get_json(resp)

            assert isinstance(data, dict), (
                f"响应数据不是 JSON 对象，实际类型：{type(data).__name__}"
            )
            assert key in data, f"响应中未包含字段 {key}"

    @staticmethod
    def body_equals(resp, expected: dict):
        with allure.step("断言响应体等于预期"):
            data = AssertHelper._get_json(resp)

            assert isinstance(expected, dict), (
                f"预期响应体必须是字典，实际类型：{type(expected).__name__}"
            )
            assert data == expected, (
                f"响应体不一致:\n实际 {data}\n预期 {expected}"
            )
    @staticmethod
    def response_time(resp, max_ms: int = 2000):
        cost = resp.elapsed.total_seconds() * 1000
        with allure.step(f"断言响应时间 < {max_ms}ms (实际 {cost:.0f}ms)"):
            assert cost < max_ms, f"响应过慢: {cost:.0f}ms"

    @staticmethod
    def _get_json(resp):
        try:
            return resp.json()
        except ValueError as e:
            raise AssertionError(
                f"响应内容不是合法的 JSON，实际响应内容：{resp.text[:500]}"
            ) from e