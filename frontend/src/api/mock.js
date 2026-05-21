import product from '../data/product.json'

function wait(ms) {
  return new Promise((r) => setTimeout(r, ms))
}

export async function getProduct(id) {
  await wait(500)
  if (id !== product.id) {
    throw new Error('商品不存在')
  }
  return JSON.parse(JSON.stringify(product))
}

export async function addToCart(skuId, qty) {
  await wait(300)
  const sku = product.skus.find((s) => s.id === skuId)
  if (!sku) throw new Error('sku 无效')
  if (sku.stock <= 0) throw new Error('该规格暂无库存')
  if (qty < 1 || qty > sku.stock) throw new Error('数量不对')
  return { ok: true }
}
