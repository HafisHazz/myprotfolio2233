export default function ExperienceSection({ experience }) {
  return (
    <section id="exp">
      <h2 className="h2 g">Experience</h2>
      <div className="exp-list">
        {experience.map((job) => (
          <article className="exp-card" key={`${job.company}-${job.period}`}>
            <div className="exp-head">
              <div>
                <h3>{job.role}</h3>
                <p className="exp-company">
                  {job.company} &middot; {job.location}
                </p>
              </div>
              <div className="exp-meta">
                <span className="exp-period">{job.period}</span>
                <small>{job.summary}</small>
              </div>
            </div>
            <ul className="exp-bullets">
              {job.highlights.map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          </article>
        ))}
      </div>
    </section>
  )
}
