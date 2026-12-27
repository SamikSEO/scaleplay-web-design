// Pass existing library instances. Each enhancement owns only its own resources.
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches

export function reveal(gsap, root) {
  if (!gsap || reduced()) return () => {}
  const ctx = gsap.context(() => {
    const targets = root.querySelectorAll('[data-reveal]')
    if (targets.length) gsap.from(targets, {
      y: 14, opacity: 0, stagger: .055, duration: .44, ease: 'power2.out'
    })
  }, root)
  return () => ctx.revert()
}

export function smoothScroll(Lenis) {
  if (!Lenis || reduced()) return () => {}
  const lenis = new Lenis({autoRaf:false, anchors:true})
  let frame
  function tick(time) {
    lenis.raf(time)
    frame = requestAnimationFrame(tick)
  }
  frame = requestAnimationFrame(tick)
  return () => { cancelAnimationFrame(frame); lenis.destroy() }
}

// Keep the accessible HTML gallery visible. This canvas is a decorative sibling.
// Supply Three.js, an empty canvas and caller-owned textures, in gallery order.
export function orbit(THREE, canvas, textures) {
  const fallback = () => { canvas.hidden=true; return () => {} }
  if (!THREE || !textures.length || reduced()) return fallback()
  let renderer
  try { renderer = new THREE.WebGLRenderer({canvas,alpha:true,antialias:true}) }
  catch { return fallback() }
  canvas.hidden=false
  const scene=new THREE.Scene()
  const camera=new THREE.PerspectiveCamera(42,1,.1,30)
  camera.position.z=6
  const geo=new THREE.PlaneGeometry(1,1)
  const cards=textures.map(map=>{
    const card=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({map,side:THREE.DoubleSide}))
    const ratio=map.image.width/map.image.height
    card.scale.set(Math.min(1,ratio),Math.min(1,1/ratio),1)
    scene.add(card)
    return card
  })
  function resize(){
    const w=canvas.clientWidth,h=canvas.clientHeight
    if (!w || !h) return
    camera.aspect=w/h
    camera.position.z=2+4/Math.min(1,camera.aspect)
    camera.updateProjectionMatrix()
    renderer.setPixelRatio(Math.min(devicePixelRatio,1.75))
    renderer.setSize(w,h,false)
  }
  const size=new ResizeObserver(resize)
  size.observe(canvas)
  resize()
  let frame, visible=false, angle=0, last=0, disposed=false
  function draw(now) {
    angle+=Math.min(now-last,50)*.00018
    last=now
    cards.forEach((card,i)=>{
      const a=angle+2*Math.PI*i/cards.length
      card.position.set(1.65*Math.sin(a),.32*Math.cos(a),1.4*Math.cos(a))
      card.rotation.y=.25*Math.sin(a)
    })
    renderer.render(scene,camera)
    frame=requestAnimationFrame(draw)
  }
  function sync() {
    cancelAnimationFrame(frame)
    if (!disposed && visible && !document.hidden && !reduced()) frame=requestAnimationFrame(draw)
  }
  const observer=new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;sync()})
  observer.observe(canvas)
  document.addEventListener('visibilitychange',sync)
  function cleanup(){
    if(disposed) return
    disposed=true
    sync()
    size.disconnect()
    observer.disconnect()
    document.removeEventListener('visibilitychange',sync)
    canvas.removeEventListener('webglcontextlost',cleanup)
    geo.dispose()
    cards.forEach(c=>c.material.dispose())
    renderer.dispose()
    canvas.hidden=true
  }
  canvas.addEventListener('webglcontextlost',cleanup)
  return cleanup
}

// Recreate on preference changes. Supply a mount function returning one disposer.
export function responsiveMotion(mount) {
  const mq=matchMedia('(prefers-reduced-motion: reduce)')
  let dispose
  function update(){ dispose?.(); dispose=mq.matches ? undefined : mount() }
  mq.addEventListener('change',update)
  update()
  return ()=>{mq.removeEventListener('change',update);dispose?.()}
}
