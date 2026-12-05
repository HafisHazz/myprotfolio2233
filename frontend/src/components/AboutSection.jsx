import { Fragment, useEffect, useMemo, useRef } from 'react'

export default function AboutSection({ about }) {
  const textRef = useRef(null)
  const charRefs = useRef([])

  const words = useMemo(() => about.bio.split(' '), [about.bio])

  const totalChars = useMemo(
    () => words.reduce((acc, word) => acc + word.length, 0),
    [words],
  )

  useEffect(() => {
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches

    const update = () => {
      const ap = textRef.current
      if (!ap) return
      const r = ap.getBoundingClientRect()
      const h = window.innerHeight
      const a = h * 0.8
      const b = h * 0.2
      const p = Math.min(1, Math.max(0, (a - r.top) / (a - b + r.height)))

      charRefs.current.forEach((span, index) => {
        if (!span) return
        const start = index / totalChars - 0.1
        const end = index / totalChars + 0.05
        const v = reduceMotion
          ? 1
          : Math.min(1, Math.max(0, (p - start) / (end - start)))
        span.style.opacity = String(0.2 + 0.8 * v)
      })
    }

    update()
    window.addEventListener('scroll', update, { passive: true })
    window.addEventListener('resize', update)
    return () => {
      window.removeEventListener('scroll', update)
      window.removeEventListener('resize', update)
    }
  }, [totalChars])

  let charCursor = 0

  return (
    <section id="about">
      <div className="prop vinyl" />
      <div className="prop bars">
        {about.bar_heights.map((height, idx) => (
          <i key={idx} style={{ height: `${height}%` }} />
        ))}
      </div>
      <div className="prop pie" />
      <div className="prop cur" />

      <div className="t0">
        <h2 className="h2 g">{about.heading}</h2>
        <p id="ap" ref={textRef} aria-label={about.bio}>
          {words.map((word, wordIdx) => (
            <Fragment key={`${word}-${wordIdx}`}>
              <span
                style={{ display: 'inline-block', opacity: 1 }}
                aria-hidden="true"
              >
                {Array.from(word).map((ch, chIdx) => {
                  const globalIndex = charCursor++
                  return (
                    <span
                      key={chIdx}
                      className="char"
                      ref={(el) => {
                        charRefs.current[globalIndex] = el
                      }}
                    >
                      {ch}
                    </span>
                  )
                })}
              </span>
              {wordIdx < words.length - 1 ? ' ' : null}
            </Fragment>
          ))}
        </p>
        <a className="btn" href={about.cta_href}>
          {about.cta_label}
        </a>
      </div>
    </section>
  )
}
