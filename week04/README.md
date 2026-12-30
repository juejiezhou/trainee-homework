# 第 4 周 · 结业项目：待办清单服务

## 项目说明
用 Python 标准库实现的待办清单 HTTP 服务，数据存在 SQLite（`todos.db`），重启服务后数据仍在。

## 环境要求
- Python 3.8+（无需安装第三方库）

## 怎么跑起来
1. 进入目录：
   cd week04
2. 启动服务：
   python3 app.py
3. 服务默认监听 `http://127.0.0.1:8000`

## 接口说明
- `GET /todos`：返回全部待办，JSON 数组
- `POST /todos`：新增一条，请求体 JSON 需包含 `title` 字段
- `GET /todos?q=关键词`：按 title 模糊匹配；查不到返回 404
- 请求体不是合法 JSON 或缺少 title，返回 400

## curl 调用示例
```bash
# 新增一条
curl -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"买牛奶"}'

# 查看全部
curl http://127.0.0.1:8000/todos

# 按关键词过滤（中文需 URL 编码）
curl "http://127.0.0.1:8000/todos?q=%E7%89%9B%E5%A5%B6"
```

## 数据持久
数据保存在 `todos.db`（SQLite），已加入 `.gitignore`，重启服务数据还在。

## 遇到的问题
- 测试中文关键词 `?q=牛奶` 时一直返回 404，原因是 URL 里的中文需要正确解码，后来在服务端用 `parse_qs(..., encoding="utf-8")` 处理，并用 URL 编码后的地址测试才通过。
- 在 PowerShell 里直接敲 `curl` 会变成 `Invoke-WebRequest`，参数不兼容，后面统一在 WSL Ubuntu 里用真正的 `curl` 测试。
- 中途 WSL 虚拟磁盘损坏重建过一次环境，重新克隆仓库、配置 Git 用户信息和 MTU 后才继续。

## 心得
这次结业项目把前面学的东西串了起来：用 Python 标准库起 HTTP 服务、用 SQLite 做持久化、处理 JSON 请求和返回、处理 400/404 状态码，再通过 Git 一步步提交。之前觉得这些知识点是分散的，自己动手写完一遍后，对“服务端收到请求—解析—查数据库—返回 JSON”这条链路清楚了很多。另外也踩了中文编码和 PowerShell `curl` 别名这些坑，实际动手比光看教程印象深。
