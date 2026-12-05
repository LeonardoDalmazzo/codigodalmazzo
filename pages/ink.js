import { alignmentProgress, kineticTravel } from '../scripts/animations/scroll.js';

const settings = { revolution: 2300, radius: 36, diameter: 20, morphEnd: .48, entryVisible: .5, ripple: .055, splashScale: 1 };
// A letra é marcada com data-impact no HTML. Aim escolhe a posição ao
// longo da borda visível; o ângulo da tinta usa os eixos de tela.
const surfaces = {
  torre: { normal: [0,-1], aim: .7, angle: 150 },
  helice: { normal: [-1,0], aim: .5, angle: 0 },
  toro: { normal: [0,1], aim: .55, angle: 212 },
};
const clamp = x => Math.max(0, Math.min(1, x));
const mix = (a, b, t) => a + (b - a) * t;
const smooth = t => t * t * (3 - 2 * t);
const between = (y, a, b) => clamp((y - a) / Math.max(1, b - a));
const ramp = (progress, start, end) => clamp((progress - start) / (end - start));
const inside = (value, low, high) => Math.max(low, Math.min(high, value));
const tau = 2 * Math.PI;

function glyphContact(ctx, target, surface, baseline) {
  const font = getComputedStyle(target);
  const size = parseFloat(font.fontSize);
  const scale = 2;
  const pad = Math.ceil(size * .2);
  const originY = Math.ceil(size * 1.3);
  const rect = target.getBoundingClientRect();
  ctx.canvas.width = Math.ceil((size * 2 + pad * 2) * scale);
  ctx.canvas.height = Math.ceil((originY + size * .6) * scale);
  ctx.scale(scale, scale);
  ctx.font = font.fontWeight+' '+font.fontSize+' '+font.fontFamily;
  ctx.fillText(target.textContent, pad, originY);
  const {width, height, data} = ctx.getImageData(0, 0, ctx.canvas.width, ctx.canvas.height);
  const [nx, ny] = surface.normal;
  const ink = ctx.measureText(target.textContent);
  const along = nx ? originY - ink.actualBoundingBoxAscent + surface.aim * (ink.actualBoundingBoxAscent + ink.actualBoundingBoxDescent)
    : pad - ink.actualBoundingBoxLeft + surface.aim * (ink.actualBoundingBoxLeft + ink.actualBoundingBoxRight);
  // Primeiro corte opaco na direção de chegada. Dentro desse corte,
  // seleciona o pixel mais próximo da mira, mesmo em contornos curvos.
  for (let row = 0; row < (nx ? width : height); row++) {
    let best = -1;
    const edge = ny > 0 ? height - 1 - row : row;
    for (let col = 0; col < (nx ? height : width); col++) {
      const index = nx ? col * width + edge : edge * width + col;
      if (data[index*4+3] >= 128 && (best < 0 || Math.abs(col-along*scale) < Math.abs(best-along*scale))) best = col;
    }
    if (best >= 0) return [rect.left-pad+((nx ? edge : best)+.5)/scale,
      baseline-originY+((nx ? best : edge)+.5)/scale];
  }
  return [rect.left, baseline];
}

function paintArea(word, fill, x, y, angle, size) {
  const range = document.createRange();
  range.setStart(word, 0);
  range.setEndBefore(fill);
  const text = range.getBoundingClientRect();
  const box = word.getBoundingClientRect();
  const dx = Math.cos(angle * Math.PI / 180), dy = Math.sin(angle * Math.PI / 180);
  const u = [], v = [];
  for (const px of [text.left-size*.1,text.right+size*.1]) {
    for (const py of [text.top-size*.1,text.bottom+size*.1]) {
      u.push((px-x)*dx+(py-y)*dy);
      v.push(-(px-x)*dy+(py-y)*dx);
    }
  }
  return { x:x-box.left, y:y-box.top, dx, dy, front:Math.max(...u), back:Math.min(...u),
    low:Math.min(...v), high:Math.max(...v), wave:size*settings.ripple };
}

function paintWord(item, p) {
  if (p === item.lastPaint) return;
  item.lastPaint = p;
  if (p === 0 || p === 1) {
    item.fill.style.clipPath = p ? 'none' : 'inset(100%)';
    return;
  }
  const a = item.area, forward = [], backward = [];
  function point(u,v) {
    return (a.x+u*a.dx-v*a.dy).toFixed(2)+'px '+(a.y+u*a.dy+v*a.dx).toFixed(2)+'px';
  }
  for (let i=0; i<=20; i++) {
    const t = i/20;
    const v = mix(a.low,a.high,t) * (1-(1-p)**3);
    const ripple = a.wave * Math.sin(Math.PI*p) * (Math.sin(t*17+p*4)+.45*Math.sin(t*34-p*5));
    forward.push(point(a.front*p+ripple,v));
    backward.push(point(a.back*p**1.22+ripple*.35,v));
  }
  item.fill.style.clipPath = 'polygon('+forward.concat(backward.reverse()).join(',')+')';
}

// Leque local apontando para cima. Ângulo, alcance e comprimento em diâmetros
// da esfera; a orientação da superfície de contato vem do símbolo.
const sprayDrops = [
  [-108, 2.1, .26], [-88, 3.5, .48], [-73, 2.7, .28], [-56, 3.9, .42],
  [-34, 2.2, .19], [-17, 3.1, .34], [9, 1.9, .22], [32, 3.4, .39],
  [53, 2.6, .23], [71, 4.1, .45], [88, 2.4, .32], [111, 1.8, .19],
];

function createSpray() {
  const spray = document.createElement('div');
  spray.className = 'ink-spray';
  spray.hidden = true;
  const ns = 'http://www.w3.org/2000/svg';
  const crown = document.createElementNS(ns, 'svg');
  crown.setAttribute('class', 'ink-crown');
  crown.setAttribute('viewBox', '-50 -50 100 100');
  const liquid = document.createElementNS(ns, 'path');
  liquid.setAttribute('d', 'M-9 6 C-19 5 -24 1 -32 0 Q-46 -2 -43 -5 Q-41 -7 -32 -5 C-19 -2 -20 -7 -28 -15 Q-34 -24 -30 -24 C-26 -25 -22 -12 -16 -12 C-11 -12 -15 -23 -16 -28 Q-17 -33 -14 -32 C-10 -30 -11 -12 -4 -10 C3 -8 1 -18 6 -20 C11 -22 5 -8 12 -9 C18 -10 22 -26 27 -25 C32 -23 20 -11 20 -8 C22 -4 32 -12 39 -13 Q46 -14 40 -10 C28 -5 27 -1 19 3 C12 7 0 10 -9 6Z');
  crown.append(liquid);
  spray.append(crown);
  for (const [angle, reach, size] of sprayDrops) {
    const drop = document.createElement('i');
    drop.className = 'ink-drop';
    drop.style.setProperty('--angle', angle+'deg');
    drop.style.setProperty('--reach', -reach+'em');
    drop.style.setProperty('--size', size+'em');
    spray.append(drop);
  }
  return spray;
}

function paintSpray(spray, fill) {
  spray.hidden = fill <= 0 || fill >= .90;
  if (spray.hidden) return;
  const spread = 1 - (1 - ramp(fill, 0, .26)) ** 2;
  const drain = smooth(ramp(fill, .30, .70));
  spray.style.setProperty('--fan-width', settings.splashScale * (.2 + spread * (1 - .4 * drain)));
  spray.style.setProperty('--fan-height', settings.splashScale * (.08 + spread * (1 - .85 * drain)));
  spray.style.setProperty('--fan-opacity', smooth(ramp(fill, 0, .065)) * (1 - drain));
  const flight = ramp(fill, .045, .90);
  spray.style.setProperty('--eject', .12 + .88 * (1 - (1-flight)**2));
  spray.style.setProperty('--drop-opacity', smooth(ramp(flight, 0, .16)) * (1-smooth(ramp(flight,.49,1))));
  spray.style.setProperty('--stretch', 1.6 - flight);
}

function curve(a, b, c, d, t) {
  const s = 1 - t;
  return a.map((v, i) => s ** 3 * v + 3 * s * s * t * b[i] + 3 * s * t * t * c[i] + t ** 3 * d[i]);
}

function approach(shape, from, target, area, t, panelTop) {
  // Todos os pontos de controle estão na viewport. A curva de Bézier fica
  // dentro do seu polígono de controle, inclusive enquanto o painel entra.
  const { left, right, width, height, inset, floor } = area;
  const x = inside(target[0], inset, width - inset);
  const y = inside(target[1] + panelTop, inset, floor);
  const to = [x, y];
  if (shape === 'torre') return curve(from, [x, from[1]], [x, Math.max(inset, y - height * .17)], to, t);
  const edge = shape === 'helice' ? left : right;
  const side = [edge, Math.max(inset, y - height * .13)];
  if (t < .5) return curve(from, [edge, from[1]], [edge, Math.max(inset, side[1] - height * .15)], side, t * 2);
  if (shape === 'helice') return curve(side, [edge, y], [mix(edge,x,.4), y], to, 2*t-1);
  const bottom = [mix(edge,x,.45), Math.min(floor, y + height * .16)];
  if (t < .79) return curve(side, [edge, bottom[1]], [edge, bottom[1]], bottom, (t-.5)/.29);
  return curve(bottom, [x, bottom[1]], [x, mix(bottom[1],y,.5)], to, (t-.79)/.21);
}

function init(scene) {
  const divisions = document.querySelector('#divisoes');
  const services = document.querySelector('#servicos');
  const panel = scene.firstElementChild;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const layer = document.createElement('div');
  layer.className = 'ink-layer';
  layer.setAttribute('aria-hidden','true');
  layer.hidden = true;
  document.body.append(layer);
  const items = [...scene.querySelectorAll('.kinetic__word')].map(word => {
    const shape = word.dataset.shape;
    const original = divisions.querySelector('.geometry[data-shape="' + shape + '"]');
    const carrier = document.createElement('div');
    carrier.className = 'ink-carrier';
    carrier.dataset.shape = shape;
    const copy = original.cloneNode(true);
    copy.removeAttribute('style');
    const ball = document.createElement('i');
    ball.className = 'ink-ball';
    carrier.append(copy, ball);
    const spray = createSpray();
    carrier.append(spray);
    layer.append(carrier);
    const fill = document.createElement('span');
    fill.textContent = word.textContent;
    fill.className = 'ink-fill';
    fill.setAttribute('aria-hidden','true');
    word.append(fill);
    return {shape, original, word, carrier, copy, ball, spray, fill};
  });
  const metrics = document.createElement('canvas').getContext('2d', {willReadFrequently:true});
  scene.style.setProperty('--ink-alignment', alignmentProgress);
  scene.setAttribute('data-ink-ready','');
  let layout, frame = 0, phase = 0, previousTime = null, lastRestState = null;
  function measure() {
    lastRestState = null;
    scene.setAttribute('data-ink-measuring','');
    const sr = services.getBoundingClientRect();
    const pr = panel.getBoundingClientRect();
    const top = scene.getBoundingClientRect().top + scrollY;
    const height = innerHeight;
    const width = document.documentElement.clientWidth;
    const serviceTop = sr.top + scrollY;
    const divisionPanel = divisions.firstElementChild.getBoundingClientRect();
    const start = serviceTop - (divisions.hasAttribute('data-pin') ? divisionPanel.height : height);
    const distance = kineticTravel(scene);
    const paintLength = parseFloat(getComputedStyle(scene,'::after').height) || 0;
    const mobile = !divisions.hasAttribute('data-pin');
    const accordion = services.querySelector('.accordion').getBoundingClientRect();
    const lane = mobile ? sr.left * .55 : (accordion.left + services.querySelector('.section-head').getBoundingClientRect().right) / 2;
    const endMorph = start + Math.min(sr.height * settings.morphEnd, height * .5);
    const split = Math.max(serviceTop, top - height * (1 - settings.entryVisible));
    const diameter = mobile ? 12 : settings.diameter;
    const radius = mobile ? 9 : settings.radius;
    const inset = diameter / 2 + Math.min(width, height) * .025;
    const floor = height - inset;
    const orbitStart = inside(serviceTop + sr.height * .12 - endMorph, inset + radius, floor - radius);
    const orbitEnd = inside((top - split) * .91, inset + radius, floor - radius);
    layout = {start, endMorph, split, top, width, height, orbitStart, orbitEnd, impact:top+distance*alignmentProgress,
      distance, paintLength, mobile, radius, lane:inside(lane,inset+radius,width-inset-radius), inset, floor,
      left:Math.max(inset,width*.055), right:Math.min(width-inset,width*.945)};
    layer.style.setProperty('--diameter', diameter+'px');
    for (const item of items) {
      const slot = item.original.parentElement.getBoundingClientRect();
      item.source = [slot.left+slot.width/2, slot.top-divisionPanel.top+slot.height/2];
      item.copy.style.width = slot.width+'px';
      item.copy.style.height = slot.height+'px';
      const target = item.word.querySelector('[data-impact]');
      const baseline = document.createElement('i');
      baseline.style.display = 'inline-block';
      target.append(baseline);
      const base = baseline.getBoundingClientRect().top;
      baseline.remove();
      const surface = surfaces[item.shape];
      const [x,y] = glyphContact(metrics,target,surface,base);
      const [nx,ny] = surface.normal;
      item.target = [x+nx*diameter/2,y-pr.top+ny*diameter/2];
      item.spray.style.left = -nx*diameter/2+'px';
      item.spray.style.top = -ny*diameter/2+'px';
      item.ball.style.transformOrigin = (50-nx*50)+'% '+(50-ny*50)+'%';
      item.area = paintArea(item.word,item.fill,x,y,surface.angle,parseFloat(getComputedStyle(target).fontSize));
      item.lastPaint = null;
    }
    scene.removeAttribute('data-ink-measuring');
    schedule();
  }

  function paint(time) {
    frame = 0;
    const l = layout, y = scrollY;
    const simple = reduced.matches || l.distance <= 0;
    const active = !simple && y > l.start && y < l.impact + l.paintLength;
    const orbit = active && y >= l.endMorph && y < l.split;
    if (orbit && previousTime !== null) phase = (phase + Math.min(64,time-previousTime)*tau/settings.revolution) % tau;
    previousTime = orbit ? time : null;
    const fill = simple ? 1 : between(y,l.impact,l.impact+l.paintLength);
    const restState = active ? null : fill;
    if (!active && restState === lastRestState) return;
    lastRestState = restState;
    divisions.classList.toggle('ink-departed', active && !l.mobile);
    layer.hidden = !active;
    scene.toggleAttribute('data-ink-aligned',simple || y >= l.impact);
    const morph = smooth(between(y,l.start,l.endMorph));
    const drift = between(y,l.endMorph,l.split);
    const path = between(y,l.split,l.impact);
    for (const [i,item] of items.entries()) {
      paintWord(item,fill);
      if (!active) continue;
      // Prolonga a tangente da fase orbital real durante os primeiros
      // instantes da liberação. Esse trecho adicional é reversível pelo scroll.
      const release = Math.min(1, path / .18);
      const angle = phase+i*tau/3 + .45 * release * (2 - release);
      const dx = l.radius*Math.cos(angle), dy = l.radius*Math.sin(angle);
      let x = l.lane+dx, py = mix(l.orbitStart,l.orbitEnd,drift)+dy + Math.max(0,l.endMorph-y);
      if (y < l.endMorph && !l.mobile) {
        x = mix(item.source[0],x,morph);
        py = mix(item.source[1]+l.start-y,py,morph);
      } else if (y >= l.split) {
        const panelTop = Math.max(0,l.top-y);
        const carry = (l.orbitEnd - l.orbitStart) / (l.split - l.endMorph);
        const origin = [x, inside(l.orbitEnd + (y-l.split)*carry + dy,l.inset,l.floor)];
        [x,py] = approach(item.shape,origin,item.target,l,smooth(path),panelTop);
      }
      item.carrier.style.transform = 'translate3d('+x+'px,'+py+'px,0)';
      item.copy.style.opacity = l.mobile ? 0 : 1-morph;
      item.copy.style.transform = 'scale('+mix(1,.055,morph)+')';
      if (!l.mobile && morph<1) item.copy.style.color = getComputedStyle(item.original).color;
      const squash = smooth(ramp(fill,0,.085));
      const lateral = item.shape === 'helice';
      const wide = 1 + 1.25*squash, thin = 1 - .80*squash;
      const size = mix(.5,1,morph);
      item.ball.style.opacity = morph*(1-smooth(ramp(fill,.035,.115)));
      item.ball.style.transform = 'scale('+size*(lateral ? thin : wide)+','+size*(lateral ? wide : thin)+')';
      if (fill > 0 || !item.spray.hidden) paintSpray(item.spray, fill);
    }
    if (orbit && !document.hidden) schedule();
  }
  function schedule() {
    if (!frame && !document.hidden) frame = requestAnimationFrame(paint);
  }
  window.addEventListener('scroll',schedule,{passive:true});
  window.addEventListener('resize',measure);
  reduced.addEventListener('change',measure);
  document.addEventListener('visibilitychange',()=>{ previousTime=null; schedule(); });
  const resize = new ResizeObserver(measure);
  for (const node of [document.body,divisions,services,panel,scene.querySelector('h2')]) resize.observe(node);
  document.fonts.ready.then(measure);
  measure();
}

const scene = document.querySelector('[data-ink-story]');
if (scene && new URLSearchParams(location.search).get('tinta') !== '0' && 'ResizeObserver' in window) init(scene);
