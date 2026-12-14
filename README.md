# PyTest-API-Automation

**基于 Python + Pytest + Requests 的接口自动化测试框架**

## 项目介绍

本项目是一个基于 Python 的接口自动化测试框架，采用模块化分层设计，对接口请求、测试数据、断言逻辑和测试报告进行统一管理。

目前使用公开 API 服务 JSONPlaceholder 作为演示测试环境，实现用户和帖子模块的接口自动化测试，支持数据驱动、多环境配置、异常处理、日志记录及 Allure 测试报告生成。

## 技术栈

| 技术 | 用途 |
|---|---|
| Python 3.11 | 项目开发语言 |
| Requests | HTTP 请求封装 |
| Pytest | 测试用例组织与执行 |
| PyYAML | YAML 配置及测试数据管理 |
| Allure | 自动化测试报告 |
| Logging | 日志记录 |
| Git | 版本管理 |
| GitHub Actions | 持续集成配置 |

## 项目结构

```text
PyTest-API-Automation/
├── .github/
│   └── workflows/
│       └── api-tests.yml       # GitHub Actions 配置
├── common/
│   ├── assertions.py           # 统一断言封装
│   ├── data_loader.py          # 测试数据加载
│   ├── logger.py               # 日志封装
│   └── request_helper.py       # HTTP 请求封装
├── config/
│   ├── environments/
│   │   ├── dev.yaml            # 开发环境配置
│   │   └── prod.yaml           # 生产环境配置模板
│   └── settings.py             # 配置加载
├── core/
│   └── base_api.py             # API 基础封装
├── testcases/
│   ├── test_assertions.py      # 断言模块测试
│   ├── test_post_api.py        # 帖子接口测试
│   ├── test_request_exception.py # 请求异常测试
│   └── test_user_api.py        # 用户接口测试
├── test_data/
│   ├── posts.json
│   └── users.yaml
├── utils/
│   └── report_helper.py        # Allure 报告生成
├── reports/
├── conftest.py                 # 全局 Fixture
├── pytest.ini                  # Pytest 配置
├── requirements.txt
├── run_tests.bat
└── run_tests.sh
```

## 核心功能

### 1. 请求封装

基于 Requests 封装通用请求类，支持 GET、POST、PUT、PATCH、DELETE 等 HTTP 请求方式，统一管理请求地址、请求头和超时时间，并对请求异常进行处理。

### 2. 多环境配置

使用 YAML 管理不同环境的接口地址、超时时间和请求头，通过环境变量 `TEST_ENV` 切换测试环境，实现配置与测试代码分离。

### 3. 测试用例管理

基于 Pytest 组织测试用例，使用 Fixture 管理请求客户端和 API 对象，通过参数化及 YAML 测试数据实现数据驱动测试。

### 4. 统一断言与异常处理

封装状态码、JSON 字段、响应体及响应时间等断言方法，并结合 Allure Step 记录断言过程，提高测试失败时的定位效率。

### 5. 日志与测试报告

使用 Logging 记录请求信息及异常信息，结合 Allure 自动收集测试执行结果、请求响应附件和测试步骤，支持生成 HTML 测试报告。

### 6. 持续集成配置

配置 GitHub Actions 工作流，在代码 Push 或 Pull Request 时自动安装依赖并执行 Pytest 测试，同时上传测试结果及 Allure 报告产物。

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的GitHub用户名/PyTest-API-Automation.git
cd PyTest-API-Automation
```

### 2. 创建虚拟环境

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.venv\Scripts\Activate.ps1
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 执行测试

默认使用 dev 环境：

```bash
python -m pytest
```

Windows PowerShell 指定环境：

```powershell
$env:TEST_ENV="dev"
python -m pytest
```

### 5. 生成 Allure 测试报告

首先确保已经安装 Allure Commandline。

执行：

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

打开报告：

```bash
allure open reports/allure-report
```

## 测试覆盖情况

当前已实现的测试场景包括：

- 用户列表查询及响应字段校验
- 用户详情查询及字段校验
- 用户接口参数化测试
- 不存在用户的边界测试
- 帖子创建、查询及更新测试
- 不存在帖子的边界测试
- HTTP 请求超时异常测试
- 断言工具异常及边界测试

**当前本地测试结果：18 passed。**

## 后续优化方向

- 增加 Token 自动获取及鉴权管理
- 接入 MySQL，实现接口响应与数据库数据联合校验
- 扩展业务场景及测试用例覆盖
- 完善 GitHub Actions 持续集成流程

---

**项目方向：软件测试 / 测试开发**