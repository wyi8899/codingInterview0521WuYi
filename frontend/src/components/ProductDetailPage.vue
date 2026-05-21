<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { fetchProductDetail, addToCart as addToCartApi } from '../api/mock'
import { trackAddToCart } from '../utils/analytics'
import CartBadge from './CartBadge.vue'
import VariantSelector from './VariantSelector.vue'
import QuantityControl from './QuantityControl.vue'

const PRODUCT_ID = 'prod-001'

const loading = ref(true)
const error = ref('')
const product = ref(null)
const selectedColor = ref('')
const selectedCapacity = ref('')
const quantity = ref(1)
const cartCount = ref(0)
const adding = ref(false)
const toast = ref('')

const currentSku = computed(() => {
  if (!product.value) return null
  return product.value.skus.find(
    (sku) => sku.color === selectedColor.value && sku.capacity === selectedCapacity.value,
  )
})

const isOutOfStock = computed(() => !currentSku.value || currentSku.value.stock <= 0)

const stockLabel = computed(() => {
  if (!currentSku.value) return ''
  if (currentSku.value.stock <= 0) return 'Out of stock'
  if (currentSku.value.stock <= 5) return `Only ${currentSku.value.stock} left`
  return 'In stock'
})

const formattedPrice = computed(() => {
  if (!currentSku.value) return '--'
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(currentSku.value.price)
})

const productImage = computed(() => {
  if (!product.value || !selectedColor.value) return ''
  return product.value.images[selectedColor.value] || Object.values(product.value.images)[0]
})

watch(currentSku, (sku) => {
  if (!sku) return
  quantity.value = Math.min(Math.max(quantity.value, 1), Math.max(sku.stock, 1))
})

async function loadProduct() {
  loading.value = true
  error.value = ''

  try {
    const data = await fetchProductDetail(PRODUCT_ID)
    product.value = data
    selectedColor.value = data.variants.colors[0].id
    selectedCapacity.value = data.variants.capacities[0].id
    quantity.value = 1
  } catch (err) {
    error.value = err.message || 'Something went wrong.'
  } finally {
    loading.value = false
  }
}

function showToast(message) {
  toast.value = message
  window.setTimeout(() => {
    toast.value = ''
  }, 2800)
}

async function handleAddToCart() {
  if (!currentSku.value || isOutOfStock.value || adding.value) return

  adding.value = true

  try {
    const result = await addToCartApi({
      skuId: currentSku.value.id,
      quantity: quantity.value,
    })

    cartCount.value += quantity.value
    trackAddToCart({
      productId: product.value.id,
      skuId: currentSku.value.id,
      quantity: quantity.value,
      price: currentSku.value.price,
    })
    showToast(result.message)
  } catch (err) {
    showToast(err.message || 'Failed to add to cart.')
  } finally {
    adding.value = false
  }
}

onMounted(loadProduct)
</script>

<template>
  <div class="pdp">
    <header class="pdp__header">
      <h1 class="pdp__brand">ShopDemo</h1>
      <CartBadge :count="cartCount" />
    </header>

    <div v-if="loading" class="pdp__state">
      <div class="pdp__spinner" aria-hidden="true"></div>
      <p>Loading product...</p>
    </div>

    <div v-else-if="error" class="pdp__state pdp__state--error">
      <p>{{ error }}</p>
      <button type="button" class="pdp__retry" @click="loadProduct">Retry</button>
    </div>

    <main v-else class="pdp__content">
      <section class="pdp__gallery">
        <img
          :src="productImage"
          :alt="product.name"
          class="pdp__image"
          loading="lazy"
          width="800"
          height="800"
        />
      </section>

      <section class="pdp__info">
        <h2 class="pdp__title">{{ product.name }}</h2>
        <p class="pdp__price">{{ formattedPrice }}</p>
        <p
          class="pdp__stock"
          :class="{
            'pdp__stock--out': isOutOfStock,
            'pdp__stock--low': !isOutOfStock && currentSku?.stock <= 5,
          }"
        >
          {{ stockLabel }}
        </p>

        <VariantSelector
          v-model="selectedColor"
          label="Color"
          :options="product.variants.colors"
        />

        <VariantSelector
          v-model="selectedCapacity"
          label="Capacity"
          :options="product.variants.capacities"
        />

        <QuantityControl
          v-model="quantity"
          :max="Math.max(currentSku?.stock || 1, 1)"
          :disabled="isOutOfStock"
        />

        <button
          type="button"
          class="pdp__add-btn"
          :disabled="isOutOfStock || adding"
          @click="handleAddToCart"
        >
          {{ isOutOfStock ? 'Out of Stock' : adding ? 'Adding...' : 'Add to Cart' }}
        </button>

        <article class="pdp__description">
          <h3>Description</h3>
          <p>{{ product.description }}</p>
        </article>
      </section>
    </main>

    <Transition name="toast">
      <div v-if="toast" class="pdp__toast" role="status">{{ toast }}</div>
    </Transition>
  </div>
</template>

<style scoped>
.pdp {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px 20px 48px;
}

.pdp__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 32px;
  padding-bottom: 16px;
  border-bottom: 1px solid #eee;
}

.pdp__brand {
  margin: 0;
  font-size: 22px;
  font-weight: 700;
  color: #1a1a2e;
}

.pdp__state {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding: 80px 20px;
  color: #666;
}

.pdp__state--error {
  color: #c0392b;
}

.pdp__spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #eee;
  border-top-color: #1a1a2e;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.pdp__retry {
  padding: 10px 20px;
  border: none;
  border-radius: 8px;
  background: #1a1a2e;
  color: #fff;
  cursor: pointer;
}

.pdp__content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 48px;
}

.pdp__gallery {
  background: #f8f8f8;
  border-radius: 16px;
  overflow: hidden;
}

.pdp__image {
  display: block;
  width: 100%;
  height: auto;
  aspect-ratio: 1;
  object-fit: cover;
}

.pdp__info {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.pdp__title {
  margin: 0;
  font-size: 28px;
  line-height: 1.3;
  color: #1a1a2e;
}

.pdp__price {
  margin: 0;
  font-size: 26px;
  font-weight: 700;
  color: #e94560;
}

.pdp__stock {
  margin: -8px 0 0;
  font-size: 14px;
  font-weight: 600;
  color: #27ae60;
}

.pdp__stock--low {
  color: #e67e22;
}

.pdp__stock--out {
  color: #c0392b;
}

.pdp__add-btn {
  margin-top: 8px;
  padding: 16px 24px;
  border: none;
  border-radius: 10px;
  background: #1a1a2e;
  color: #fff;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.15s;
}

.pdp__add-btn:disabled {
  background: #bbb;
  cursor: not-allowed;
}

.pdp__description {
  margin-top: 12px;
  padding-top: 20px;
  border-top: 1px solid #eee;
}

.pdp__description h3 {
  margin: 0 0 10px;
  font-size: 16px;
}

.pdp__description p {
  margin: 0;
  line-height: 1.7;
  color: #555;
}

.pdp__toast {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  padding: 14px 24px;
  border-radius: 10px;
  background: #1a1a2e;
  color: #fff;
  font-size: 14px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
  z-index: 100;
}

.toast-enter-active,
.toast-leave-active {
  transition: opacity 0.25s, transform 0.25s;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(-50%) translateY(12px);
}

@media (max-width: 768px) {
  .pdp__content {
    grid-template-columns: 1fr;
    gap: 24px;
  }
}
</style>
