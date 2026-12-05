import { useEffect, useRef, useState } from 'react'

export default function HeroSection({ nav, hero }) {
  const magRef = useRef(null)
  const [imgFailed, setImgFailed] = useState(false)

  useEffect(() => {
    const mg = magRef.current
    if (!mg) return

    const pad = 150
    const str = 3

    const handleMouseMove = (e) => {
      const r = mg.getBoundingClientRect()
      const cx = r.left + r.width / 2
      const cy = r.top + r.height / 2
      const near =
        Math.abs(cx - e.clientX) < r.width / 2 + pad &&
        Math.abs(cy - e.clientY) < r.height / 2 + pad

      mg.style.transition = near
        ? 'transform .3s ease-out'
        : 'transform .6s ease-in-out'
      mg.style.transform = near
        ? `translate3d(${(e.clientX - cx) / str}px,${(e.clientY - cy) / str}px,0)`
        : 'translate3d(0,0,0)'
    }

    document.addEventListener('mousemove', handleMouseMove)
    return () => document.removeEventListener('mousemove', handleMouseMove)
  }, [])

  return (
    <section id="hero">
      <nav>
        {nav.map((item) => (
          <a key={item.href} href={item.href}>
            {item.label}
          </a>
        ))}
      </nav>

      <h1 className="hh g">{hero.greeting}</h1>

      <div id="mag" ref={magRef}>
        <div className="card">
          {imgFailed ? (
            <div className="photo-fallback" aria-label={hero.photo_alt}>
              HM
              <small>Data Analyst</small>
            </div>
          ) : (
            <img
              src={hero.photo_src}
              alt={hero.photo_alt}
              onError={() => setImgFailed(true)}
            />
          )}
        </div>
      </div>

      {hero.chips.map((chip) => (
        <span
          key={chip.label}
          className="chip"
          style={{
            left: chip.left ?? undefined,
            right: chip.right ?? undefined,
            top: chip.top,
            animationDelay: chip.animation_delay ?? undefined,
          }}
        >
          {chip.label}
        </span>
      ))}

      <div className="bar">
        <p>{hero.tagline}</p>
        <a className="btn" href={hero.cta_href}>
          {hero.cta_label}
        </a>
      </div>
    </section>
  )
}
