export default function ContactSection({ contact }) {
  return (
    <section id="ct">
      <h2 className="h2 g">{contact.heading}</h2>
      <p>{contact.portfolio_handle}</p>
      <a className="btn" href={`mailto:${contact.email}`}>
        {contact.email}
      </a>
      <div className="ln">
        {contact.links.map((link) => (
          <a key={link.href} href={link.href}>
            {link.label}
          </a>
        ))}
      </div>
      <p style={{ opacity: 0.5, fontSize: '0.9rem' }}>
        {contact.location_line}
      </p>
    </section>
  )
}
