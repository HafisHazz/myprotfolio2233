import { useEffect, useState } from 'react'
import AboutSection from './components/AboutSection'
import ContactSection from './components/ContactSection'
import CredentialsSection from './components/CredentialsSection'
import ExperienceSection from './components/ExperienceSection'
import HeroSection from './components/HeroSection'
import MarqueeSection from './components/MarqueeSection'
import ProjectsSection from './components/ProjectsSection'
import SkillsSection from './components/SkillsSection'

export default function App() {
  const [portfolio, setPortfolio] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    const controller = new AbortController()

    async function loadPortfolio() {
      try {
        const res = await fetch('/api/portfolio', {
          signal: controller.signal,
        })
        if (!res.ok) {
          throw new Error(`Backend responded with ${res.status}`)
        }
        const data = await res.json()
        document.title = data.hero.title
        setPortfolio(data)
      } catch (err) {
        if (err.name !== 'AbortError') {
          setError(err.message || 'Failed to load portfolio from Python backend.')
        }
      }
    }

    loadPortfolio()
    return () => controller.abort()
  }, [])

  if (error) {
    return (
      <main className="status-screen">
        <h1 className="h2 g" style={{ fontSize: 'clamp(2rem, 6vw, 4rem)' }}>
          Backend Unavailable
        </h1>
        <p>{error}</p>
        <p style={{ opacity: 0.7, fontSize: '0.95rem' }}>
          Start the Python FastAPI server on port 8000 and refresh.
        </p>
      </main>
    )
  }

  if (!portfolio) {
    return (
      <main className="status-screen">
        <p style={{ opacity: 0.7, letterSpacing: '0.1em', textTransform: 'uppercase' }}>
          Loading portfolio...
        </p>
      </main>
    )
  }

  return (
    <>
      <HeroSection nav={portfolio.nav} hero={portfolio.hero} />
      <MarqueeSection skills={portfolio.marquee_skills} />
      <AboutSection about={portfolio.about} />
      <SkillsSection skills={portfolio.skills} />
      <ExperienceSection experience={portfolio.experience} />
      <ProjectsSection projects={portfolio.projects} />
      <CredentialsSection
        education={portfolio.education}
        certifications={portfolio.certifications}
        achievements={portfolio.achievements}
      />
      <ContactSection contact={portfolio.contact} />
    </>
  )
}
