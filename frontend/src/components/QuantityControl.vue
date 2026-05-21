<script setup>
const props = defineProps({
  modelValue: Number,
  max: Number,
  disabled: Boolean,
})
const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <div class="qty">
    <span>数量</span>
    <button type="button" :disabled="disabled || modelValue <= 1" @click="emit('update:modelValue', modelValue - 1)">-</button>
    <span class="num">{{ modelValue }}</span>
    <button type="button" :disabled="disabled || modelValue >= max" @click="emit('update:modelValue', modelValue + 1)">+</button>
  </div>
</template>

<style scoped>
.qty {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 16px 0;
}
button {
  width: 32px;
  height: 32px;
  border: 1px solid #ccc;
  background: #fff;
  cursor: pointer;
}
button:disabled { opacity: 0.4; cursor: not-allowed; }
.num { min-width: 24px; text-align: center; }
</style>
