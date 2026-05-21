<script setup>
import { computed } from 'vue'

const props = defineProps({
  modelValue: {
    type: Number,
    required: true,
  },
  max: {
    type: Number,
    required: true,
  },
  disabled: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['update:modelValue'])

const canDecrease = computed(() => !props.disabled && props.modelValue > 1)
const canIncrease = computed(() => !props.disabled && props.modelValue < props.max)

function decrease() {
  if (canDecrease.value) {
    emit('update:modelValue', props.modelValue - 1)
  }
}

function increase() {
  if (canIncrease.value) {
    emit('update:modelValue', props.modelValue + 1)
  }
}
</script>

<template>
  <div class="quantity-control">
    <span class="quantity-control__label">Quantity</span>
    <div class="quantity-control__group">
      <button
        type="button"
        class="quantity-control__btn"
        :disabled="!canDecrease"
        aria-label="Decrease quantity"
        @click="decrease"
      >
        −
      </button>
      <span class="quantity-control__value" aria-live="polite">{{ modelValue }}</span>
      <button
        type="button"
        class="quantity-control__btn"
        :disabled="!canIncrease"
        aria-label="Increase quantity"
        @click="increase"
      >
        +
      </button>
    </div>
  </div>
</template>

<style scoped>
.quantity-control {
  display: flex;
  align-items: center;
  gap: 16px;
}

.quantity-control__label {
  font-size: 14px;
  font-weight: 600;
  color: #444;
}

.quantity-control__group {
  display: inline-flex;
  align-items: center;
  border: 2px solid #ddd;
  border-radius: 8px;
  overflow: hidden;
}

.quantity-control__btn {
  width: 40px;
  height: 40px;
  border: none;
  background: #f7f7f7;
  font-size: 20px;
  cursor: pointer;
}

.quantity-control__btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

.quantity-control__value {
  min-width: 44px;
  text-align: center;
  font-weight: 600;
}
</style>
