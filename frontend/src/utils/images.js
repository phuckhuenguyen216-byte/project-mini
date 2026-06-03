export function getProductImage(product, fallbackPath) {
  return product?.thumbnail || fallbackPath;
}

export function createImageFallbackHandler(fallbackPath) {
  return (event) => {
    if (event.currentTarget.src.endsWith(fallbackPath)) return;
    event.currentTarget.src = fallbackPath;
  };
}
