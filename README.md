# Coding Interview Assessment

本仓库包含四道面试题的完整解答，目录结构符合题目要求。

```
A/          # Task A — Mystic Waves (Python)
B/          # Task B — CargoCraft Fleet (Python)
C/          # Task C — Xero API 问答题 (Markdown)
frontend/   # Frontend — 电商 PDP (Vue 3)
```

---

## Task A — Mystic Waves

能量序列交替为 `x, -x, x, -x, ...`，从 `x` 开始。

**规律：** n 为奇数时总和为 `x`，n 为偶数时总和为 `0`。

### 运行

```bash
python3 A/solution.py < input.txt
```

### 示例

输入：
```
4
1 4
2 5
3 6
4 7
```

输出：
```
0
2
0
4
```

---

## Task B — CargoCraft Fleet

Type A 飞船 4 个推进单元，Type B 飞船 6 个推进单元。给定总单元数 n，求最少和最多飞船数量；无解输出 `-1`。

### 运行

```bash
python3 B/solution.py < input.txt
```

### 示例

输入：
```
4
4
7
24
998244353998244352
```

输出：
```
1 1
-1
4 6
166374058999707392 249561088499561088
```

---

## Task C — Xero API Questions

书面回答见 [C/answers.md](./C/answers.md)。

---

## Frontend — Product Detail Page (Vue 3)

基于 **Vue 3 + Vite** 实现的电商商品详情页（PDP），支持：

- 商品图片、名称、价格、库存状态展示
- 两个规格维度：**颜色** + **容量**
- 切换规格后价格与库存联动更新
- 数量控制（最小 1，最大为当前 SKU 库存）
- 加入购物车成功提示 + 购物车数量角标
- Mock API（商品详情 + 加购）
- Loading / API Error / Out of Stock 状态处理
- 图片 lazy loading
- 简单 analytics 事件（`add_to_cart`，控制台输出）

### 环境要求

- Node.js 18+
- npm 9+

### 运行

```bash
cd frontend
npm install
npm run dev
```

浏览器打开终端显示的本地地址（默认 `http://localhost:5173`）。

### 构建

```bash
cd frontend
npm run build
npm run preview
```

### 模拟 API 错误

编辑 `frontend/src/api/mock.js`，将 `SIMULATE_ERROR` 设为 `true` 即可测试错误态。

---

## Assumptions（假设）

| 任务 | 假设 |
|------|------|
| A | 输入格式符合题意，x 和 n 均为正整数 |
| B | 每种类型飞船数量为非负整数；n 为奇数时无解（4a+6b 必为偶数） |
| C | 基于 Xero Accounting API 2.0 官方文档作答 |
| Frontend | 使用 Mock 数据代替真实后端；货币固定 USD；单商品 PDP；购物车仅维护页面内数量，不做持久化 |

---

## 技术栈说明

- Task A & B：Python 3（题目要求）
- Task C：Markdown 书面作答
- Frontend：Vue 3 + Vite + 原生 CSS（符合你的前端技术栈偏好）
