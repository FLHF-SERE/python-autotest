# Python 接口自动化测试示例

用 pytest + requests 对一个公开 API 做接口自动化测试，覆盖**正常场景、异常场景、参数化、字段校验**四类用例。

## 为什么要做这个项目

求职时岗位普遍要求「能独立编写 Python 自动化脚本」。这个项目用来证明：能设计用例、能写断言、能跑通、能把代码放到 Git 仓库。

## 技术栈

| 工具 | 用途 |
|---|---|
| Python 3.14 | 运行环境 |
| pytest | 测试框架，负责用例组织和执行 |
| requests | 发 HTTP 请求，调用被测接口 |
| pytest-html | 生成 HTML 测试报告 |

## 项目结构

```
python-autotest/
├── test_posts_api.py   # 测试用例（9 个）
├── conftest.py         # pytest 全局配置与公共 fixture
├── requirements.txt    # 依赖清单
├── .venv/              # 项目独立虚拟环境（已 gitignore，不进仓库）
├── .gitignore          # 排除缓存和报告
└── README.md
```

## 环境准备

项目使用 **venv 虚拟环境隔离依赖**，避免污染系统全局 Python。首次运行前创建：

```bash
# 1. 创建虚拟环境（基于 Python 3.14）
py -3.14 -m venv .venv

# 2. 安装依赖
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

> `.venv/` 已在 `.gitignore` 中排除，不会被提交到仓库。

## 怎么跑

```bash
# 方式一：先激活虚拟环境（PowerShell）
.\.venv\Scripts\Activate.ps1
pytest

# 方式二：不激活，直接调用虚拟环境里的解释器（推荐，最稳）
.\.venv\Scripts\python.exe -m pytest
```

常用命令：

```bash
# 跑全部用例（详细模式）
.\.venv\Scripts\python.exe -m pytest test_posts_api.py -v

# 只跑某个类
.\.venv\Scripts\python.exe -m pytest test_posts_api.py::TestGetPost -v

# 生成 HTML 报告
.\.venv\Scripts\python.exe -m pytest test_posts_api.py --html=report.html --self-contained-html
```

> 若激活时报「无法加载文件，因为在此系统上禁止运行脚本」，先执行一次：
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### PyCharm 配置

`Settings → Project → Python Interpreter → Add Interpreter → Existing`，选择：

```
D:\python\python-autotest\.venv\Scripts\python.exe
```

## 用例设计说明

被测接口来自 [JSONPlaceholder](https://jsonplaceholder.typicode.com)，是一个公开的假数据 API，不需要注册。

| 用例 | 类型 | 验证点 |
|---|---|---|
| `test_get_post_by_id` | 正常 | 状态码 200；id 回显正确；title/body/userId 三个必填字段都在 |
| `test_get_post_not_found` | 异常 | 查不存在的 id 返回 404，不能返回 200 |
| `test_get_multiple_ids` | 参数化 | 4 个不同 id 批量验证，一次覆盖多条数据 |
| `test_create_post_success` | 正常 | 新增返回 201；提交的字段被正确回显 |
| `test_create_post_missing_field` | 异常 | 缺字段时的实际行为（记录当前行为，真实项目里这是提 bug 的入口） |
| `test_delete_post` | 正常 | 删除返回 200 |

### 设计思路

1. **正常 + 异常成对出现**。只测「能查出来」不够，还要测「查不到时返回什么」。这是接口测试最容易漏的地方。
2. **用参数化代替复制粘贴**。`test_get_multiple_ids` 用 `@pytest.mark.parametrize` 一次跑 4 个 id，代码只有一份。
3. **断言要具体**。不写 `assert resp.status_code == 200` 就结束，还要断言返回体的字段和值，否则接口返回空对象也会通过。
4. **把「当前行为」固定下来**。`test_create_post_missing_field` 里那个公开接口不校验字段，缺字段也返回 201。真实项目里这是缺陷，我用断言把现状记录清楚，而不是假装它是对的。

## 已知局限

- 被测的是公开假数据 API，不写库，所以「新增后再查」这类有状态的用例无法验证。
- 没有做鉴权、没有做并发/性能测试，属于功能层接口测试。
- 下一步计划：接入真实登录接口，加 token 管理；用 Allure 替换 HTML 报告。

## 更新记录

- 2026-11-27 完成初版，9 个用例全部通过
- 2026-11-30 改用 venv 虚拟环境隔离依赖，README 补充环境准备与运行说明

## 作者

方楠 | 2026.11
