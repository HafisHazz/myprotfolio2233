export default function SkillsSection({ skills }) {
  return (
    <section id="sv">
      <h2 className="h2">Skills</h2>
      {skills.map((item) => (
        <div className="it" key={item.number}>
          <b>{item.number}</b>
          <div>
            <h3>{item.title}</h3>
            <p>{item.description}</p>
          </div>
        </div>
      ))}
    </section>
  )
}
