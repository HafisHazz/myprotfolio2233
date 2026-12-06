export default function CredentialsSection({
  education,
  certifications,
  achievements,
}) {
  return (
    <section id="cred">
      <h2 className="h2">Credentials</h2>
      <div className="cred-grid">
        <div className="cred-block">
          <h3>Education</h3>
          {education.map((edu) => (
            <div className="cred-item" key={edu.degree}>
              <strong>{edu.degree}</strong>
              <p>{edu.institution}</p>
              <span className="cred-year">{edu.year}</span>
            </div>
          ))}
        </div>

        <div className="cred-block">
          <h3>Certifications</h3>
          {certifications.map((cert) => (
            <div className="cred-item" key={cert.title}>
              <strong>{cert.title}</strong>
              <p>
                {cert.issuer} ({cert.year})
              </p>
            </div>
          ))}
        </div>

        <div className="cred-block cred-wide">
          <h3>Key Achievements</h3>
          <ul className="cred-list">
            {achievements.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  )
}
