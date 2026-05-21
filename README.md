# Coding Interview

```
A/          Python - Mystic Waves
B/          Python - CargoCraft Fleet
C/          Xero API 问答题
frontend/   Vue3 商品详情页
```

## A

```bash
python3 A/solution.py < A/sample_input.txt
```

## B

```bash
python3 B/solution.py < B/sample_input.txt
```

## C

见 `C/answers.md`

## Frontend

```bash
cd frontend
npm install
npm run dev
```

本地打开 http://localhost:5173

用的是 mock 数据，没有接真实后端。购物车数量只在当前页面里维护，刷新会清零。

## 说明

- A/B 按 stdin 读入，stdout 输出
- 前端 Vue3 + Vite，规格选了颜色和容量两个维度
- mock 接口在 `frontend/src/api/mock.js`
