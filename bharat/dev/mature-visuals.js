// mature-visuals.js — optional battlefield aftermath layer for Akhand Bharat (Sindh, 711 CE).
// Palette: dried oxblood, umber, rust, ochre dust, bronze haze. No bright modern gore.
// Gated entirely on window.MATURE. Never mutates units, game state, or saves.
(function () {
  'use strict';

  const CFG = {
    maxParticles: 380, maxPools: 60, maxSplats: 200,
    woundThreshold: 0.6,
    bleedThreshold: 0.3,
    dryTime: 20,
    tint: 0.2,
    vignette: 0.5,
    grain: 0.05,
    sunSide: -1,
    hpRatio: u => (u.maxHp ? Math.max(0, u.hp) / u.maxHp : 1),
    isDead:  u => u.hp <= 0 || u.dead === true || u.alive === false,
    pos:     u => ({ x: u.x, y: u.y }),
    radius:  u => u.r || u.radius || u.size || 10,
    project: (x, y) => ({ x, y, s: 1 }),
  };

  const C = {
    fresh:  [72, 20, 14],
    dried:  [66, 42, 28],
    rust:   [92, 48, 30],
    crust:  [110, 86, 62],
    dust:   [138, 114, 84],
    smoke:  [74, 64, 52],
    ember:  [186, 122, 58],
    shadow: [22, 14, 9],
    tint:   [182, 148, 110],
    haze:   [150, 118, 80],
  };
  const rgba = (c, a) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  const mix = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];

  const on = () => window.MATURE === true;
  const state = new WeakMap();
  const particles = [], pools = [], splats = [];
  let t = 0, carnage = 0, aftermath = 0, aftermathTarget = 0, seedN = 1;
  let vigCache = null, sunCache = null, grainPat = null, grainCtx = null;
  const TAU = Math.PI * 2;
  const R = Math.random;

  function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0 || 1; }
  function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return (s >>> 0) / 4294967296; }; }

  function getState(u) {
    let st = state.get(u);
    if (!st) {
      const r = rng(u.id != null ? hash(String(u.id)) : Math.imul(seedN++, 2654435761));
      st = { wounds: [], last: null, dead: false, drip: r() * 0.8 };
      for (let i = 0; i < 5; i++) st.wounds.push({ a: r() * TAU, d: 0.15 + r() * 0.55, s: 0.12 + r() * 0.14, rot: r() * Math.PI, g: r() });
      state.set(u, st);
    }
    return st;
  }

  function push(arr, item, max) { if (arr.length >= max) arr.shift(); arr.push(item); }
  const emit = p => push(particles, p, CFG.maxParticles);

  function lobes(n, seed) {
    const r = rng(seed), out = [];
    for (let i = 0; i < n; i++) out.push({ dx: (r() - 0.5) * 0.9, dy: (r() - 0.5) * 0.5, k: 0.45 + r() * 0.5, rot: r() * Math.PI });
    return out;
  }

  function impact(x, y, dmg, r) {
    const drops = Math.min(8, 1 + Math.round(dmg * 18)), power = r * (2.5 + dmg * 6);
    for (let i = 0; i < drops; i++) {
      const a = R() * TAU, v = power * (0.3 + R() * 0.7);
      emit({ type: 'blood', x, y, z: r * 0.5 * R(), vx: Math.cos(a) * v, vy: Math.sin(a) * v * 0.5,
             vz: 15 + R() * power * 0.6, life: 0, max: 1.5, size: 0.8 + R() * 1.4 });
    }
    dustPuff(x, y + r * 0.4, r, 3 + Math.round(dmg * 6));
  }

  function dustPuff(x, y, r, n) {
    for (let i = 0; i < n; i++) emit({ type: 'dust', x: x + (R() - 0.5) * r, y, z: R() * 2,
      vx: (R() - 0.5) * 14, vy: 0, vz: 4 + R() * 8, life: 0, max: 0.9 + R() * 0.9, size: r * (0.25 + R() * 0.3) });
  }

  function onDeath(x, y, r) {
    impact(x, y, 0.5, r);
    dustPuff(x, y + r * 0.3, r * 1.4, 10);
    push(pools, { type: 'scorch', x, y: y + r * 0.2, r: r * 1.4, grow: 0, born: t, lobes: lobes(3, hash(x + ':' + y)) }, CFG.maxPools);
    push(pools, { type: 'pool', x: x + (R() - 0.5) * r * 0.4, y: y + r * 0.3, r: r * (0.75 + R() * 0.4),
                  grow: 4, born: t, lobes: lobes(4, (R() * 1e9) | 0) }, CFG.maxPools);
    for (let i = 0; i < 4; i++) emit({ type: 'smoke', x: x + (R() - 0.5) * r, y, z: 0,
      vx: (R() - 0.5) * 5, vy: 0, vz: 6 + R() * 8, life: 0, max: 3 + R() * 2.5, size: r * (0.4 + R() * 0.4) });
    carnage = Math.min(1, carnage + 0.07);
  }

  function update(dt, units) {
    if (!on()) return;
    dt = Math.min(dt || 0.016, 0.1); t += dt;
    carnage = Math.max(0, carnage - dt * 0.02);
    aftermath += (aftermathTarget - aftermath) * Math.min(1, dt * 0.6);

    if (units) for (const u of units) {
      if (!u) continue;
      const st = getState(u), hp = CFG.hpRatio(u), p = CFG.pos(u), r = CFG.radius(u);
      if (CFG.isDead(u)) { if (!st.dead) { st.dead = true; onDeath(p.x, p.y, r); } continue; }
      if (st.dead) { st.dead = false; st.last = hp; }
      if (st.last != null && hp < st.last - 0.001) impact(p.x, p.y, st.last - hp, r);
      st.last = hp;
      if (hp < CFG.bleedThreshold) {
        st.drip -= dt;
        if (st.drip <= 0) {
          st.drip = 0.4 + hp * 2 + R() * 0.5;
          const w = st.wounds[(R() * st.wounds.length) | 0];
          emit({ type: 'blood', x: p.x + Math.cos(w.a) * w.d * r, y: p.y + Math.sin(w.a) * w.d * r,
                 z: r * 0.45, vx: 0, vy: 0, vz: 0, life: 0, max: 1.5, size: 1.1 });
        }
      }
    }

    if (aftermath > 0.05 && pools.length) {
      if (R() < dt * aftermath * 6) {
        const d = pools[(R() * pools.length) | 0];
        emit({ type: 'ember', x: d.x + (R() - 0.5) * d.r, y: d.y, z: 2, vx: (R() - 0.5) * 6, vy: 0,
               vz: 10 + R() * 14, life: 0, max: 1.5 + R() * 1.5, size: 1.3 });
      }
      if (R() < dt * aftermath * 10) {
        const d = pools[(R() * pools.length) | 0];
        emit({ type: 'mote', x: d.x + (R() - 0.5) * d.r * 4, y: d.y + (R() - 0.5) * d.r * 2, z: 4 + R() * 20,
               vx: CFG.sunSide * -(4 + R() * 6), vy: 0, vz: (R() - 0.5) * 2, life: 0, max: 4 + R() * 3, size: 1 });
      }
    }

    for (let i = particles.length - 1; i >= 0; i--) {
      const q = particles[i]; q.life += dt;
      if (q.type === 'blood') {
        q.vz -= 260 * dt; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt;
        if (q.z <= 0) {
          if (R() < 0.45) push(splats, { x: q.x, y: q.y, r: q.size * (1 + R() * 0.8), born: t, lobes: lobes(2, (R() * 1e9) | 0) }, CFG.maxSplats);
          particles.splice(i, 1); continue;
        }
      } else {
        q.x += q.vx * dt; q.z += q.vz * dt;
        if (q.type === 'smoke' || q.type === 'dust') { q.size += dt * (q.type === 'dust' ? 6 : 3); q.vx *= 0.97; }
      }
      if (q.life >= q.max) particles.splice(i, 1);
    }
  }

  function ell(ctx, x, y, rx, ry, rot) { ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot, 0, TAU); ctx.fill(); }
  function blot(ctx, x, y, rr, lob) { for (const l of lob) ell(ctx, x + l.dx * rr, y + l.dy * rr, rr * l.k, rr * l.k * 0.55, l.rot); }
  const dryK = born => Math.min(1, (t - born) / CFG.dryTime);

  function drawGround(ctx) {
    if (!on()) return;
    ctx.save();
    for (const d of pools) {
      const p = CFG.project(d.x, d.y);
      if (d.type === 'scorch') {
        const rr = d.r * p.s, g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, rr);
        g.addColorStop(0, rgba(C.shadow, 0.32)); g.addColorStop(1, rgba(C.shadow, 0));
        ctx.globalAlpha = 1; ctx.fillStyle = g; ell(ctx, p.x, p.y, rr, rr * 0.55, 0);
        continue;
      }
      const grow = Math.min(1, (t - d.born) / d.grow), dk = dryK(d.born);
      const rr = d.r * p.s * (0.35 + 0.65 * Math.sqrt(grow));
      ctx.globalAlpha = 0.18 + 0.22 * dk; ctx.fillStyle = rgba(C.crust, 1); blot(ctx, p.x, p.y, rr * 1.12, d.lobes);
      ctx.globalAlpha = 0.62 - 0.14 * dk; ctx.fillStyle = rgba(mix(C.fresh, C.dried, dk), 1); blot(ctx, p.x, p.y, rr, d.lobes);
      if (dk < 0.6) { ctx.globalAlpha = 0.12 * (1 - dk / 0.6); ctx.fillStyle = rgba(C.rust, 1);
        ell(ctx, p.x - rr * 0.2, p.y - rr * 0.1, rr * 0.35, rr * 0.15, d.lobes[0].rot); }
    }
    for (const s of splats) {
      const p = CFG.project(s.x, s.y), dk = dryK(s.born);
      ctx.globalAlpha = 0.55 - 0.2 * dk; ctx.fillStyle = rgba(mix(C.fresh, C.dried, dk), 1);
      blot(ctx, p.x, p.y, s.r * p.s, s.lobes);
    }
    ctx.restore();
  }

  function drawUnitOverlay(ctx, u, x, y, r) {
    if (!on() || CFG.isDead(u)) return;
    const hp = CFG.hpRatio(u);
    if (hp >= CFG.woundThreshold) return;
    const sev = (CFG.woundThreshold - hp) / CFG.woundThreshold, st = getState(u);
    ctx.save();
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.clip();
    ctx.globalAlpha = 0.16 * sev; ctx.fillStyle = rgba(C.dust, 1); ctx.fillRect(x - r, y - r, r * 2, r * 2);
    ctx.globalAlpha = 0.22 * sev; ctx.fillStyle = rgba(C.shadow, 1); ctx.fillRect(x - r, y - r, r * 2, r * 2);
    const n = Math.ceil(sev * st.wounds.length);
    for (let i = 0; i < n; i++) {
      const w = st.wounds[i], wx = x + Math.cos(w.a) * w.d * r, wy = y + Math.sin(w.a) * w.d * r, ws = w.s * r;
      const col = mix(C.dried, C.fresh, 0.35 + 0.4 * sev * w.g);
      ctx.globalAlpha = 0.35 + 0.3 * sev; ctx.fillStyle = rgba(C.rust, 1); ell(ctx, wx, wy, ws * 1.3, ws * 0.8, w.rot);
      ctx.globalAlpha = 0.55 + 0.3 * sev; ctx.fillStyle = rgba(col, 1);    ell(ctx, wx, wy, ws * 0.7, ws * 0.4, w.rot);
      if (hp < CFG.bleedThreshold) {
        ctx.globalAlpha = 0.4; ctx.fillStyle = rgba(C.fresh, 1);
        ctx.fillRect(wx - 0.5, wy, 1, ws * (1.2 + w.g));
      }
    }
    ctx.restore();
  }

  function drawParticles(ctx) {
    if (!on() || !particles.length) return;
    ctx.save();
    for (const q of particles) {
      const p = CFG.project(q.x, q.y), y = p.y - q.z * p.s, f = 1 - q.life / q.max;
      switch (q.type) {
        case 'blood': {
          ctx.globalAlpha = 0.85; ctx.fillStyle = rgba(C.fresh, 1);
          const s = q.size * p.s; ctx.fillRect(p.x - s / 2, y - s / 2, s, s); break;
        }
        case 'dust':
          ctx.globalAlpha = 0.22 * f; ctx.fillStyle = rgba(C.dust, 1);
          ctx.beginPath(); ctx.arc(p.x, y, q.size * p.s, 0, TAU); ctx.fill(); break;
        case 'smoke':
          ctx.globalAlpha = 0.18 * f * Math.min(1, q.life * 2); ctx.fillStyle = rgba(C.smoke, 1);
          ctx.beginPath(); ctx.arc(p.x, y, q.size * p.s, 0, TAU); ctx.fill(); break;
        case 'ember':
          ctx.globalAlpha = f * (0.45 + 0.3 * Math.sin(q.life * 16)); ctx.fillStyle = rgba(C.ember, 1);
          ctx.fillRect(p.x - 0.6, y - 0.6, 1.2, 1.2); break;
        case 'mote':
          ctx.globalAlpha = 0.35 * Math.sin(Math.PI * q.life / q.max); ctx.fillStyle = rgba(C.crust, 1);
          ctx.fillRect(p.x, y, 1, 1); break;
      }
    }
    ctx.restore();
  }

  function makeGrain(ctx) {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d'), img = g.createImageData(128, 128), r = rng(711);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = (r() * 255) | 0;
      img.data[i] = v; img.data[i + 1] = (v * 0.86) | 0; img.data[i + 2] = (v * 0.7) | 0; img.data[i + 3] = 255;
    }
    g.putImageData(img, 0, 0);
    grainCtx = ctx; grainPat = ctx.createPattern(c, 'repeat');
  }

  function drawAtmosphere(ctx) {
    if (!on()) return;
    const w = ctx.canvas.width, h = ctx.canvas.height, heavy = carnage * 0.5 + aftermath * 0.8;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);

    ctx.globalCompositeOperation = 'multiply';
    ctx.globalAlpha = Math.min(0.5, CFG.tint * (1 + heavy));
    ctx.fillStyle = rgba(C.tint, 1); ctx.fillRect(0, 0, w, h);

    if (!sunCache || sunCache.w !== w || sunCache.h !== h || sunCache.ctx !== ctx) {
      const x0 = CFG.sunSide < 0 ? 0 : w, g = ctx.createLinearGradient(x0, 0, w - x0, h);
      g.addColorStop(0, rgba(C.haze, 0.5)); g.addColorStop(0.45, rgba(C.haze, 0)); g.addColorStop(1, rgba(C.shadow, 0.5));
      sunCache = { w, h, ctx, g };
    }
    ctx.globalCompositeOperation = 'soft-light';
    ctx.globalAlpha = 0.35 + 0.25 * aftermath; ctx.fillStyle = sunCache.g; ctx.fillRect(0, 0, w, h);

    ctx.globalCompositeOperation = 'source-over';
    if (aftermath > 0.01) { ctx.globalAlpha = 0.1 * aftermath; ctx.fillStyle = rgba(C.dust, 1); ctx.fillRect(0, 0, w, h); }

    if (!vigCache || vigCache.w !== w || vigCache.h !== h || vigCache.ctx !== ctx) {
      const g = ctx.createRadialGradient(w / 2, h / 2, Math.min(w, h) * 0.32, w / 2, h / 2, Math.max(w, h) * 0.75);
      g.addColorStop(0, rgba(C.shadow, 0)); g.addColorStop(1, rgba(C.shadow, 1));
      vigCache = { w, h, ctx, g };
    }
    ctx.globalAlpha = Math.min(0.8, CFG.vignette * (0.85 + 0.25 * heavy));
    ctx.fillStyle = vigCache.g; ctx.fillRect(0, 0, w, h);

    if (CFG.grain > 0) {
      if (!grainPat || grainCtx !== ctx) makeGrain(ctx);
      ctx.globalCompositeOperation = 'overlay';
      ctx.globalAlpha = CFG.grain;
      ctx.translate((Math.random() * 128) | 0, (Math.random() * 128) | 0);
      ctx.fillStyle = grainPat; ctx.fillRect(-128, -128, w + 256, h + 256);
    }
    ctx.restore();
  }

  window.MatureVisuals = {
    config: CFG, palette: C, update, drawGround, drawUnitOverlay, drawParticles, drawAtmosphere,
    setAftermath(v) { aftermathTarget = v ? 1 : 0; },
    reset() { particles.length = pools.length = splats.length = 0; carnage = aftermath = aftermathTarget = 0; },
  };
})();
