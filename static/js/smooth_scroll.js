if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  new Lenis({
    duration: 1.2,
    easing: t => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    anchors: true,
    autoRaf: true,
  });
}