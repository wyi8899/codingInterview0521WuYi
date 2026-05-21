<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { getProduct, addToCart } from '../api/mock'
import VariantSelector from './VariantSelector.vue'
import QuantityControl from './QuantityControl.vue'
import productImg from '../assets/hero.png'

const loading = ref(true)
const errMsg = ref('')
const product = ref(null)
const color = ref('')
const capacity = ref('')
const qty = ref(1)
const cartNum = ref(0)
const tip = ref('')

const sku = computed(() => {
  if (!product.value) return null
  return product.value.skus.find((s) => s.color === color.value && s.capacity === capacity.value)
})

const noStock = computed(() => !sku.value || sku.value.stock <= 0)

const priceText = computed(() => {
  if (!sku.value) return '--'
  return '¥' + sku.value.price
})

watch(sku, (val) => {
  if (!val || val.stock <= 0) {
    qty.value = 1
    return
  }
  if (qty.value > val.stock) qty.value = val.stock
})

async function load() {
  loading.value = true
  errMsg.value = ''
  try {
    product.value = await getProduct('1001')
    color.value = product.value.variants.colors[0].id
    capacity.value = product.value.variants.capacities[0].id
  } catch (e) {
    errMsg.value = e.message || '加载失败'
  } finally {
    loading.value = false
  }
}

async function onAddCart() {
  if (noStock.value || !sku.value) return
  try {
    await addToCart(sku.value.id, qty.value)
    cartNum.value += qty.value
    tip.value = '已加入购物车'
    setTimeout(() => { tip.value = '' }, 2000)
  } catch (e) {
    tip.value = e.message
    setTimeout(() => { tip.value = '' }, 2000)
  }
}

onMounted(load)
</script>

<template>
  <div class="wrap">
    <header>
      <span>商城 Demo</span>
      <span class="cart">购物车 {{ cartNum }}</span>
    </header>

    <div v-if="loading" class="center">加载中...</div>
    <div v-else-if="errMsg" class="center">
      <p>{{ errMsg }}</p>
      <button @click="load">重试</button>
    </div>

    <div v-else class="main">
      <img :src="productImg" :alt="product.name" class="pic" />

      <div class="info">
        <h1>{{ product.name }}</h1>
        <div class="price">{{ priceText }}</div>
        <div class="stock" :class="{ red: noStock }">
          {{ noStock ? '无货' : `库存 ${sku.stock}` }}
        </div>

        <VariantSelector v-model="color" label="颜色" :options="product.variants.colors" />
        <VariantSelector v-model="capacity" label="规格" :options="product.variants.capacities" />

        <QuantityControl v-model="qty" :max="sku?.stock || 1" :disabled="noStock" />

        <button class="add" :disabled="noStock" @click="onAddCart">
          {{ noStock ? '暂时无货' : '加入购物车' }}
        </button>

        <div class="desc">
          <h3>商品介绍</h3>
          <p>{{ product.description }}</p>
        </div>
      </div>
    </div>

    <div v-if="tip" class="tip">{{ tip }}</div>
  </div>
</template>

<style scoped>
.wrap {
  max-width: 960px;
  margin: 0 auto;
  padding: 20px;
}
header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 24px;
  padding-bottom: 12px;
  border-bottom: 1px solid #eee;
}
.cart { color: #666; }
.center {
  text-align: center;
  padding: 60px 0;
  color: #666;
}
.main {
  display: flex;
  gap: 32px;
}
.pic {
  width: 360px;
  height: 360px;
  object-fit: cover;
  background: #f5f5f5;
}
.info { flex: 1; }
h1 { margin: 0 0 12px; font-size: 22px; }
.price { font-size: 24px; color: #e44; font-weight: bold; margin-bottom: 8px; }
.stock { font-size: 13px; color: #090; margin-bottom: 12px; }
.stock.red { color: #c00; }
.add {
  margin-top: 8px;
  padding: 10px 28px;
  background: #333;
  color: #fff;
  border: none;
  cursor: pointer;
}
.add:disabled { background: #aaa; cursor: not-allowed; }
.desc {
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid #eee;
  color: #666;
  font-size: 14px;
}
.desc h3 { margin: 0 0 8px; font-size: 15px; color: #333; }
.tip {
  position: fixed;
  left: 50%;
  bottom: 40px;
  transform: translateX(-50%);
  background: rgba(0,0,0,.75);
  color: #fff;
  padding: 10px 20px;
  border-radius: 4px;
}
@media (max-width: 768px) {
  .main { flex-direction: column; }
  .pic { width: 100%; height: auto; }
}
</style>
