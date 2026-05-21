export function trackEvent(eventName, payload = {}) {
  const event = {
    event: eventName,
    timestamp: new Date().toISOString(),
    ...payload,
  }

  // Mock analytics sink — replace with GA4 / Segment / internal pipeline in production.
  console.info('[Analytics]', event)
}

export function trackAddToCart({ productId, skuId, quantity, price }) {
  trackEvent('add_to_cart', {
    productId,
    skuId,
    quantity,
    price,
    currency: 'USD',
  })
}
