/* Imperial Jewelry · Navidad 2026. Videos de campaña: sin sonido, uno a la vez, con pausa. */
(() => {
  'use strict';
  if (window.ijNavidadVideos) return;
  window.ijNavidadVideos = true;

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ratios = new Map();
  let active = null;

  const label = (card, playing) => {
    const button = card.querySelector('[data-ij-nav-toggle]');
    if (button) button.setAttribute('aria-label', playing ? button.dataset.pause : button.dataset.play);
  };

  const pause = (card, byUser) => {
    const video = card.querySelector('video');
    video.pause();
    card.classList.remove('is-playing');
    label(card, false);
    if (byUser) card.dataset.userPaused = '1';
    if (active === card) active = null;
  };

  const play = (card) => {
    if (active && active !== card) pause(active, false);
    const video = card.querySelector('video');
    if (!video.getAttribute('src')) video.setAttribute('src', video.dataset.src);
    active = card;
    video.play().then(() => {
      card.classList.add('is-playing');
      label(card, true);
    }).catch(() => {
      if (active === card) active = null;
    });
  };

  const pick = () => {
    if (reduceMotion) return;
    if (active && (ratios.get(active) || 0) >= 0.6) return;
    let best = null;
    let bestRatio = 0.6;
    ratios.forEach((ratio, card) => {
      if (card.dataset.userPaused) return;
      if (ratio > bestRatio || (!best && ratio >= bestRatio)) {
        best = card;
        bestRatio = ratio;
      }
    });
    if (best) play(best);
    else if (active) pause(active, false);
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => ratios.set(entry.target, entry.intersectionRatio));
    pick();
  }, { threshold: [0, 0.3, 0.6, 0.9] });

  const init = () => {
    document.querySelectorAll('[data-ij-nav-video]:not([data-ij-nav-ready])').forEach((card) => {
      card.setAttribute('data-ij-nav-ready', '');
      observer.observe(card);

      card.querySelector('[data-ij-nav-toggle]')?.addEventListener('click', () => {
        if (card.classList.contains('is-playing')) {
          pause(card, true);
        } else {
          delete card.dataset.userPaused;
          play(card);
        }
      });

      if (!reduceMotion && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
        card.addEventListener('pointerenter', () => {
          if (!card.dataset.userPaused && active !== card) play(card);
        });
      }
    });
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
  document.addEventListener('shopify:section:load', init);
})();
