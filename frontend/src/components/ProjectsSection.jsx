import { useEffect, useRef } from 'react'

export default function ProjectsSection({ projects }) {
  const wrapperRefs = useRef([])
  const cardRefs = useRef([])

  useEffect(() => {
    const update = () => {
      const h = window.innerHeight
      cardRefs.current.forEach((card, i) => {
        const wrapper = wrapperRefs.current[i]
        if (!card || !wrapper) return
        const wr = wrapper.getBoundingClientRect()
        const pr = Math.min(1, Math.max(0, (h - wr.top) / (h + wr.height)))
        const ts = 1 - (projects.length - 1 - i) * 0.02
        card.style.transform = `scale(${1 - (1 - ts) * pr})`
      })
    }

    update()
    window.addEventListener('scroll', update, { passive: true })
    window.addEventListener('resize', update)
    return () => {
      window.removeEventListener('scroll', update)
      window.removeEventListener('resize', update)
    }
  }, [projects])

  return (
    <section id="pr">
      <h2 className="h2 g">Projects</h2>
      <div id="stack">
        {projects.map((project, i) => (
          <div
            className="sw"
            key={project.number}
            ref={(el) => {
              wrapperRefs.current[i] = el
            }}
          >
            <div
              className="pc"
              style={{ top: `calc(5.5rem + ${i * 14}px)` }}
              ref={(el) => {
                cardRefs.current[i] = el
              }}
            >
              <div className="top">
                <b>{project.number}</b>
                <div>
                  <small>{project.category}</small>
                  <h3>{project.title}</h3>
                </div>
              </div>
              <div className="vis">
                <div className="k">
                  <strong>{project.stat.value}</strong>
                  <span>{project.stat.label}</span>
                </div>
                <div className="big">
                  <div className="ch">
                    {project.chart_data.map((val, idx) => (
                      <i key={idx} style={{ height: `${val}%` }} />
                    ))}
                  </div>
                </div>
                <div className="k2">
                  <ul className="proj-points">
                    {project.highlights.map((point, idx) => (
                      <li key={idx}>{point}</li>
                    ))}
                  </ul>
                  <div className="tags">
                    {project.tags.map((tag) => (
                      <em key={tag}>{tag}</em>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
