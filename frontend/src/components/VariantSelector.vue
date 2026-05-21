<script setup>
defineProps({
  label: {
    type: String,
    required: true,
  },
  options: {
    type: Array,
    required: true,
  },
  modelValue: {
    type: String,
    required: true,
  },
})

defineEmits(['update:modelValue'])
</script>

<template>
  <div class="variant-selector">
    <p class="variant-selector__label">{{ label }}</p>
    <div class="variant-selector__options" role="radiogroup" :aria-label="label">
      <button
        v-for="option in options"
        :key="option.id"
        type="button"
        class="variant-selector__option"
        :class="{ 'variant-selector__option--active': modelValue === option.id }"
        role="radio"
        :aria-checked="modelValue === option.id"
        @click="$emit('update:modelValue', option.id)"
      >
        {{ option.label }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.variant-selector__label {
  margin: 0 0 10px;
  font-size: 14px;
  font-weight: 600;
  color: #444;
}

.variant-selector__options {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.variant-selector__option {
  padding: 10px 16px;
  border: 2px solid #ddd;
  border-radius: 8px;
  background: #fff;
  color: #333;
  font-size: 14px;
  cursor: pointer;
  transition: border-color 0.15s, background 0.15s;
}

.variant-selector__option:hover {
  border-color: #999;
}

.variant-selector__option--active {
  border-color: #1a1a2e;
  background: #f0f2ff;
  font-weight: 600;
}
</style>
