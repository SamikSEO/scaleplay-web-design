() => {
  const issues = [], samples = [], seen = new Set()
  const report = (kind, where, detail, level = 'review') => {
    const key = JSON.stringify([kind, where, detail])
    if (!seen.has(key)) issues.push({kind, where, detail, level})
    seen.add(key)
  }
  const label = el => {
    const parts = []
    for (let n = el; n && n !== document.body; n = n.parentElement) {
      if (n.id) { parts.unshift('#' + CSS.escape(n.id)); break }
      parts.unshift(n.localName + ':nth-child(' + (1 + [...n.parentElement.children].indexOf(n)) + ')')
    }
    return parts.join(' > ') || 'body'
  }
  const visible = el => el.getClientRects().length && getComputedStyle(el).visibility === 'visible'
    && (!el.checkVisibility || el.checkVisibility({opacityProperty:true}))
  const rgb = value => /^rgba?\(/.test(value) ? value.match(/[\d.]+/g).map(Number) : null
  const luminance = c => c.slice(0,3).reduce((sum,v,i) => {
    const x = v/255
    return sum + [0.2126,0.7152,0.0722][i] * (x <= .04045 ? x/12.92 : ((x+.055)/1.055)**2.4)
  },0)
  const width = document.documentElement.clientWidth
  if (document.documentElement.scrollWidth > width+1)
    report('horizontal-scroll','html',document.documentElement.scrollWidth-width+'px excess','fix')
  const walker = document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
  const range = document.createRange()
  let node, uncertain = 0, gradients = 0, checked = 0
  const parents = new Set()
  const media = [...document.querySelectorAll('img,video,canvas,svg,picture')].filter(visible)
    .map(el=>el.getBoundingClientRect())
  while ((node = walker.nextNode())) {
    const el = node.parentElement
    if (!node.textContent.trim() || !visible(el) || el.closest('script,style,svg,template,noscript')) continue
    range.selectNodeContents(node)
    const rects = [...range.getClientRects()].filter(r=>r.width>2 && r.height>2)
    if (!rects.length) continue
    const s = getComputedStyle(el), where = label(el)
    let bg = null, unknown = false, offscreen = false
    for (let p=el; p; p=p.parentElement) {
      const css = getComputedStyle(p)
      if (+css.opacity !== 1 || css.mixBlendMode !== 'normal' || css.filter !== 'none') unknown=true
      if (!bg) {
        const c=rgb(css.backgroundColor)
        if (!c || css.backgroundImage !== 'none' || (c[3]>0 && c[3]<1)) unknown=true
        if (c && (c[3] ?? 1)===1) bg=c
      }
      if (['clip','hidden'].includes(css.overflowX) || ['clip','hidden'].includes(css.overflowY)) {
        const b=p.getBoundingClientRect()
        if (rects.every(r=>r.right<=b.left || r.left>=b.right || r.bottom<=b.top || r.top>=b.bottom)) offscreen=true
        else if (rects.some(r=>(['clip','hidden'].includes(css.overflowX) && (r.left<b.left-2 || r.right>b.right+2)) ||
          (['clip','hidden'].includes(css.overflowY) && (r.top<b.top-2 || r.bottom>b.bottom+2))))
          report('clipped-text',label(p),'Review text crossing the clipping edge')
      }
    }
    if (offscreen) continue
    if (media.some(b=>rects.some(r=>r.right>b.left && r.left<b.right && r.bottom>b.top && r.top<b.bottom))) unknown=true
    const fg=rgb(s.color)
    if (!fg || (fg[3]??1)!==1 || unknown) uncertain++
    else {
      checked++
      const [lo,hi]=[luminance(fg),luminance(bg || [255,255,255])].sort((a,b)=>a-b)
      const size=parseFloat(s.fontSize), threshold=size>=24 || (+s.fontWeight>=700 && size>=18.667) ? 3 : 4.5
      const ratio=(hi+.05)/(lo+.05)
      if (ratio<threshold) report('contrast',where,ratio.toFixed(2)+' vs '+threshold+' (computed styles)')
    }
    for (const rect of rects) samples.push({rect,where,node})
    for (let p=el;p;p=p.parentElement) parents.add(p)
  }
  samples.sort((a,b)=>a.rect.top-b.rect.top)
  for (let i=0;i<samples.length;i++) {
    const a=samples[i], r=a.rect
    for(let j=i+1;j<samples.length && samples[j].rect.top<r.bottom-3;j++) {
      const b=samples[j], t=b.rect
      if (a.node===b.node || a.where===b.where) continue
      const w=Math.min(r.right,t.right)-Math.max(r.left,t.left)
      const h=Math.min(r.bottom,t.bottom)-t.top
      if(w>3 && h>Math.min(r.height,t.height)*.25) report('text-overlap',a.where,b.where)
    }
  }
  const patterns = new Map()
  for (const el of parents) {
    if(getComputedStyle(el).backgroundImage.includes('gradient(')) gradients++
    const groups = new Map()
    for(const child of el.children) {
      if (!parents.has(child)) continue
      const signature = child.localName + '/' + [...child.children].map(c=>c.localName).join(',')
      groups.set(signature,(groups.get(signature)||0)+1)
      const s=getComputedStyle(child)
      if ((s.boxShadow!=='none'||parseFloat(s.borderRadius)>=8||parseFloat(s.borderWidth)>0)
          && child.children.length>=2) groups.set('cards',(groups.get('cards')||0)+1)
    }
    if(groups.get('cards')>=3) report('card-grid',label(el),'Check whether each box needs a boundary')
    for (const [sig,count] of groups) if(count>=3 && sig.includes(',') && sig!=='cards') {
      report('repeated-layout',label(el),count+' × '+sig)
    }
    if (el.matches('section,article')) {
      const sig=[...el.children].map(c=>c.localName).join(',')
      if(sig.includes(',')) patterns.set(sig,(patterns.get(sig)||0)+1)
    }
  }
  if(gradients>=3) report('gradient-reuse','body',gradients+' gradient backgrounds on text containers')
  for (const [sig,count] of patterns) if(count>=3) report('predictable-sequence','body',count+' sections with '+sig)
  const hero=document.querySelector('h1')
  return {issues,metrics:{textRects:samples.length,checked,uncertain,gradients,
    headline:hero ? [getComputedStyle(hero).fontFamily,getComputedStyle(hero).fontSize] : null,
    sections:[...document.querySelectorAll('main section')].map(s=>Math.round(s.getBoundingClientRect().height))}}
}
