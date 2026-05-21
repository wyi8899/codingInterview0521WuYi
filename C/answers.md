# C. API Questions

## C1

先别急着查 invoice，确认连接本身没问题：

1. 看 access token 有没有过期，过期就先 refresh。
2. 调 `GET /connections`，确认能拿到 tenant，且 tenantId 是我们期望的那个组织。
3. 再调个轻量接口做 smoke test，比如 `GET /Organisation`，带上 `Authorization` 和 `xero-tenant-id`，返回 200 基本就说明 OAuth、租户、Accounting API 都通了。

## C2

`/connections` 能过说明授权和租户绑定 OK，Invoices 失败多半是请求 Invoice 这一层的问题：

- header 是否齐全：`Authorization`、`xero-tenant-id`、`Accept`
- scope 够不够读 invoice（比如 `accounting.transactions.read`）
- URL 有没有写错，应是 `https://api.xero.com/api.xro/2.0/Invoices`
- query 里的 `where` / `page` 是否写错导致 400
- `xero-tenant-id` 是否跟 `/connections` 返回的不一致
- 看 response body，Xero 会返回具体错误信息，别只看 status code
- 如果是 429/403 要分开处理，不是同一种问题

## C3

查 invoice 列表：

```
GET https://api.xero.com/api.xro/2.0/Invoices
```

需要带 token 和 `xero-tenant-id`。可按需加 `where`、`page` 做筛选分页。

## C4

查单张 invoice，知道 InvoiceID 的话：

```
GET https://api.xero.com/api.xro/2.0/Invoices/{InvoiceID}
```

如果本地存的是发票号，可以用：

```
GET /Invoices?where=InvoiceNumber=="INV-001"
```

## C5

429 是限流，不能直接当 fatal error：

- 读 `Retry-After` 等 header，按提示等待
- 指数退避重试，加随机 jitter，限制最大重试次数
- 后台任务进队列，控制并发，别所有 worker 一起撞限流
- 读接口重试问题不大，写接口要注意幂等
- 同步接口给用户友好提示；异步任务延后执行即可
