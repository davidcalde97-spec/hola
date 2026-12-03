/* ==========================================================================
   Imperial Jewelry – Rediseño
   Comportamientos propios: carruseles de productos, accesos a filtros en
   celular y peso de la medida elegida en la ficha de producto.
   ========================================================================== */
(() => {
  'use strict';

  /* ---------------------------------------------------------------------
     Carrusel de productos. Si trae data-url, pide a Shopify la misma
     colección ordenada (más vendidos, más recientes…) y reemplaza los
     marcadores de carga por las tarjetas reales.
     --------------------------------------------------------------------- */
  class IJRail extends HTMLElement {
    connectedCallback() {
      this.sectionElement = this.closest('.shopify-section') || this.parentElement;
      this.prevButton = this.sectionElement.querySelector('[data-ij-rail-prev]');
      this.nextButton = this.sectionElement.querySelector('[data-ij-rail-next]');

      this.onPrev = () => this.move(-1);
      this.onNext = () => this.move(1);
      this.onUpdate = () => this.updateArrows();

      this.prevButton?.addEventListener('click', this.onPrev);
      this.nextButton?.addEventListener('click', this.onNext);
      this.addEventListener('scroll', this.onUpdate, { passive: true });

      this.resizeObserver = new ResizeObserver(this.onUpdate);
      this.resizeObserver.observe(this);

      if (this.dataset.url && this.getAttribute('aria-busy') === 'true') {
        this.loadObserver = new IntersectionObserver(
          (entries) => {
            if (entries.some((entry) => entry.isIntersecting)) {
              this.loadObserver.disconnect();
              this.load();
            }
          },
          { rootMargin: '700px 0px' }
        );
        this.loadObserver.observe(this);
      }

      this.updateArrows();
    }

    disconnectedCallback() {
      this.prevButton?.removeEventListener('click', this.onPrev);
      this.nextButton?.removeEventListener('click', this.onNext);
      this.resizeObserver?.disconnect();
      this.loadObserver?.disconnect();
    }

    move(direction) {
      const rtl = getComputedStyle(this).direction === 'rtl' ? -1 : 1;
      const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      this.scrollBy({ left: direction * rtl * this.clientWidth * 0.92, behavior: reduceMotion ? 'auto' : 'smooth' });
    }

    updateArrows() {
      const position = Math.abs(this.scrollLeft);
      const max = this.scrollWidth - this.clientWidth - 2;
      if (this.prevButton) this.prevButton.disabled = position <= 2;
      if (this.nextButton) this.nextButton.disabled = position >= max;
    }

    async load() {
      try {
        const response = await fetch(this.dataset.url, { credentials: 'same-origin' });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        // Cada carrusel necesita identificadores propios para la compra rápida
        const html = (await response.text()).replaceAll('product-quick-buy-ij-rail-products-', `product-quick-buy-${this.id}-`);
        const parsed = new DOMParser().parseFromString(html, 'text/html');
        const limit = Number(this.dataset.limit) || 10;
        const cards = Array.from(parsed.querySelectorAll('.ij-rail-products > *')).slice(0, limit);

        if (cards.length === 0) throw new Error('empty');

        this.replaceChildren(...cards.map((card) => document.importNode(card, true)));
      } catch (error) {
        // Sin productos o sin conexión: se oculta la sección completa en lugar de dejar marcadores vacíos
        this.sectionElement.hidden = true;
      } finally {
        this.removeAttribute('aria-busy');
        this.updateArrows();
      }
    }
  }

  if (!window.customElements.get('ij-rail')) {
    window.customElements.define('ij-rail', IJRail);
  }

  /* ---------------------------------------------------------------------
     Accesos de filtro (Material, Quilataje, Precio, Disponibilidad…):
     abren el panel de filtros y despliegan el grupo elegido.
     --------------------------------------------------------------------- */
  document.addEventListener('click', (event) => {
    const chip = event.target.closest('[data-ij-open-facet]');
    if (!chip) return;

    const drawer = document.getElementById(chip.getAttribute('aria-controls'));
    if (!drawer) return;

    const param = chip.dataset.ijOpenFacet;

    window.setTimeout(() => {
      drawer.querySelectorAll('details').forEach((details) => {
        const belongs = Array.from(details.querySelectorAll('[name]')).some((input) => input.name.startsWith(param));
        if (!belongs) return;

        const disclosure = details.closest('accordion-disclosure');
        if (disclosure && typeof disclosure.toggle === 'function') {
          disclosure.toggle(true);
        } else {
          details.open = true;
        }
        window.setTimeout(() => details.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 320);
      });
    }, 60);
  });

  /* ---------------------------------------------------------------------
     Ficha de producto: si la descripción trae la tabla "Medidas y peso por
     opción", muestra en la ficha técnica el peso de la medida elegida.
     --------------------------------------------------------------------- */
  const normalize = (value) => (value || '').toString().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();

  const readWeightTable = (root) => {
    const map = new Map();
    root.querySelectorAll('table').forEach((table) => {
      const rows = Array.from(table.rows);
      if (rows.length < 2) return;

      const headers = Array.from(rows[0].cells).map((cell) => normalize(cell.textContent));
      const weightIndex = headers.findIndex((header) => header.startsWith('peso'));
      if (weightIndex < 1) return;

      rows.slice(1).forEach((row) => {
        const option = normalize(row.cells[0]?.textContent);
        const weight = row.cells[weightIndex]?.textContent.trim();
        if (option && weight) map.set(option, weight);
      });
    });
    return map;
  };

  const initSpecs = (specs) => {
    const section = specs.closest('.shopify-section') || document;
    const weightRow = specs.querySelector('[data-ij-spec="peso"]');
    const optionRows = Array.from(specs.querySelectorAll('[data-ij-spec-option]'));
    const skuRow = specs.querySelector('[data-ij-spec="sku"]');
    const weights = readWeightTable(section);

    const update = (variant) => {
      if (!variant) return;

      optionRows.forEach((row) => {
        const value = variant.options?.[Number(row.dataset.ijSpecOption) - 1];
        if (value) row.querySelector('dd').textContent = value;
      });

      if (skuRow) {
        skuRow.hidden = !variant.sku;
        skuRow.querySelector('dd').textContent = variant.sku || '';
      }

      if (weightRow && weightRow.dataset.ijSpecSource === 'tabla') {
        const match = (variant.options || []).map((option) => weights.get(normalize(option))).find(Boolean);
        weightRow.hidden = !match;
        if (match) weightRow.querySelector('dd').textContent = match;
      }
    };

    let initial = null;
    try {
      initial = JSON.parse(specs.querySelector('script[type="application/json"]')?.textContent || 'null');
    } catch (error) {
      initial = null;
    }
    update(initial);

    section.addEventListener('variant:change', (event) => update(event.detail?.variant));
  };

  /* ---------------------------------------------------------------------
     Descripción de colección plegable ("Leer más" / "Leer menos").
     --------------------------------------------------------------------- */
  const initClamp = (content) => {
    const toggle = content.parentElement?.querySelector('[data-ij-clamp-toggle]');
    if (!toggle) return;

    if (content.scrollHeight > content.clientHeight + 4) {
      toggle.hidden = false;
    }

    toggle.addEventListener('click', () => {
      const open = content.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? toggle.dataset.less : toggle.dataset.more;
    });
  };

  /* Conversión móvil: en la galería de la ficha, el punto activo se mantiene a la vista dentro del renglón deslizable */
  const initDots = (dots) => {
    const center = () => {
      const current = dots.querySelector('[aria-current="true"]');
      if (!current || dots.scrollWidth <= dots.clientWidth) return;
      dots.scrollTo({ left: current.offsetLeft - dots.clientWidth / 2, behavior: 'smooth' });
    };
    new MutationObserver(center).observe(dots, { attributes: true, subtree: true, attributeFilter: ['aria-current'] });
    center();
  };

  const boot = () => {
    document.querySelectorAll('[data-ij-specs]:not([data-ij-ready])').forEach((specs) => {
      specs.setAttribute('data-ij-ready', '');
      initSpecs(specs);
    });

    document.querySelectorAll('.product-gallery .page-dots:not([data-ij-ready])').forEach((dots) => {
      dots.setAttribute('data-ij-ready', '');
      initDots(dots);
    });

    document.querySelectorAll('[data-ij-clamp]:not([data-ij-ready])').forEach((content) => {
      content.setAttribute('data-ij-ready', '');
      initClamp(content);
    });
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
  document.addEventListener('shopify:section:load', boot);
})();
