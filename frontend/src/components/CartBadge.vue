<script setup>
defineProps({
  count: {
    type: Number,
    default: 0,
  },
})
</script>

<template>
  <div class="cart-badge" aria-label="Shopping cart">
    <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
      <path
        fill="currentColor"
        d="M7 18c-1.1 0-1.99.9-1.99 2S5.9 22 7 22s2-.9 2-2-.9-2-2-2zm10 0c-1.1 0-1.99.9-1.99 2S15.9 22 17 22s2-.9 2-2-.9-2-2-2zM7.16 14h9.69c.75 0 1.41-.41 1.75-1.03l3.58-6.49A1 1 0 0 0 21.33 5H6.21l-.94-2H1v2h2l3.6 7.59-1.35 2.44C4.52 15.37 5.48 17 7 17h12v-2H7.42c-.14 0-.25-.11-.25-.25l.03-.12.96-1.63z"
      />
    </svg>
    <span v-if="count > 0" class="cart-badge__count">{{ count }}</span>
  </div>
</template>

<style scoped>
.cart-badge {
  position: relative;
  display: inline-flex;
  align-items: center;
  color: #1a1a2e;
}

.cart-badge__count {
  position: absolute;
  top: -8px;
  right: -10px;
  min-width: 18px;
  height: 18px;
  padding: 0 5px;
  border-radius: 999px;
  background: #e94560;
  color: #fff;
  font-size: 11px;
  font-weight: 700;
  line-height: 18px;
  text-align: center;
}
</style>
