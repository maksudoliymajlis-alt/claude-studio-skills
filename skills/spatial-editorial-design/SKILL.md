---
name: spatial-editorial-design
description: >-
  UI/UX engineering skill combining spatial glassmorphism, 3D CSS/GSAP motion,
  and newspaper-grade broadsheet editorial typography for web applications and media portals.
---

# Spatial UI & Broadsheet Editorial Design Skill

Use this skill when designing or building high-craft web interfaces, interactive dashboards, SaaS landing pages, or newspaper-grade digital publications.

## 1. Spatial & Glassmorphism Mode (SaaS / Interactive Surfaces)

- **Weightless Z-Axis Depth:** Layer deep slate canvases (`#080a10`–`#0f172a`) with diffused elevation shadows (`0 20px 40px rgba(0, 0, 0, 0.18)`) and `1px` specular borders (`rgba(255, 255, 255, 0.08)`).
- **Controlled Glassmorphism:** Reserve `backdrop-filter: blur(12px)` for sticky navigation headers, HUD overlays, and modal dialogs — never stack multiple overlapping blurs that degrade mobile GPU frame rates.
- **GPU-Safe Motion:**
  - Animate only `transform` and `opacity` (`will-change: transform` during active transitions).
  - Stagger card grid entrances by `60–100ms` (`cubic-bezier(0.22, 1, 0.36, 1)`).
  - Always honor `@media (prefers-reduced-motion: reduce)` by disabling parallax, 3D tilt, and auto-scroll motion.

## 2. Broadsheet Editorial Mode (Newsrooms & Analytical Portals)

- **Typographic Hierarchy:** Pair high-contrast editorial serif headlines with crisp grotesque UI metadata and generous reading measure (`62–72ch` body width, `1.65–1.75` line-height).
- **Hairline Grid Architecture:** Separate columns, lead stories, and dispatch rails using crisp `1px` structural hairlines rather than heavy drop-shadow boxes.
- **Zero-Runtime Content Performance:** Prefer static HTML generation (e.g., Astro + client-side WASM search like Pagefind) so article pages ship near-zero JavaScript and achieve sub-second LCP on mobile networks.
