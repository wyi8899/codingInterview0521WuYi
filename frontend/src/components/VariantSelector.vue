<script setup>
defineProps({
  label: String,
  options: Array,
  modelValue: String,
})
defineEmits(['update:modelValue'])
</script>

<template>
  <div class="row">
    <div class="label">{{ label }}</div>
    <div class="opts">
      <button
        v-for="opt in options"
        :key="opt.id"
        type="button"
        :class="{ active: modelValue === opt.id }"
        @click="$emit('update:modelValue', opt.id)"
      >
        {{ opt.label }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.row { margin-bottom: 16px; }
.label { margin-bottom: 8px; font-size: 14px; color: #666; }
.opts { display: flex; gap: 8px; flex-wrap: wrap; }
button {
  padding: 8px 14px;
  border: 1px solid #ccc;
  background: #fff;
  border-radius: 4px;
  cursor: pointer;
}
button.active {
  border-color: #333;
  background: #f5f5f5;
}
</style>
