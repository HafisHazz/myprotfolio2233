import { useEffect, useRef } from 'react'

function MarqueeRow({ items, rowRef, marginLeft }) {
  const repeated = [...items, ...items, ...items]
  return (
    <div className="row" ref={rowRef} style={{ marginLeft }}>
      {repeated.map((skill, idx) => (
        <div key={`${skill}-${idx}`} className="t">
          {skill}
        </div>
      ))}
    </div>
  )
}

export default function MarqueeSection({ skills }) {
  const sectionRef = useRef(null)
  const row1Ref = useRef(null)
  const row2Ref = useRef(null)

  const row1Skills = skills.slice(0, 11)
  const row2Skills = skills.slice(11)

  useEffect(() => {
    const update = () => {
      const mq = sectionRef.current
      const r1 = row1Ref.current
      const r2 = row2Ref.current
      if (!mq || !r1 || !r2) return

      const offset = (window.scrollY - mq.offsetTop + window.innerHeight) * 0.3
      r1.style.transform = `translateX(${offset - 200}px)`
      r2.style.transform = `translateX(${-(offset - 200)}px)`
    }

    update()
    window.addEventListener('scroll', update, { passive: true })
    window.addEventListener('resize', update)
    return () => {
      window.removeEventListener('scroll', update)
      window.removeEventListener('resize', update)
    }
  }, [skills])

  return (
    <section id="mq" ref={sectionRef}>
      <MarqueeRow items={row1Skills} rowRef={row1Ref} marginLeft="-30%" />
      <MarqueeRow items={row2Skills} rowRef={row2Ref} marginLeft="-10%" />
    </section>
  )
}
