import productData from '../data/product.json'

const LATENCY_MS = 600
const SIMULATE_ERROR = false

function delay(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms))
}

export async function fetchProductDetail(productId) {
  await delay(LATENCY_MS)

  if (SIMULATE_ERROR) {
    throw new Error('Unable to load product. Please try again later.')
  }

  if (productId !== productData.id) {
    throw new Error('Product not found.')
  }

  return structuredClone(productData)
}

export async function addToCart({ skuId, quantity }) {
  await delay(400)

  if (SIMULATE_ERROR) {
    throw new Error('Failed to add item to cart.')
  }

  const sku = productData.skus.find((item) => item.id === skuId)
  if (!sku) {
    throw new Error('Invalid SKU.')
  }

  if (sku.stock <= 0) {
    throw new Error('This variant is out of stock.')
  }

  if (quantity < 1 || quantity > sku.stock) {
    throw new Error('Invalid quantity.')
  }

  return {
    success: true,
    cartItem: {
      skuId,
      quantity,
      price: sku.price,
      name: productData.name,
    },
    message: 'Added to cart successfully!',
  }
}
