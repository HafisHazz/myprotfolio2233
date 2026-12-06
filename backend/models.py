from pydantic import BaseModel


class NavItem(BaseModel):
    label: str
    href: str


class FloatingChip(BaseModel):
    label: str
    left: str | None = None
    right: str | None = None
    top: str
    animation_delay: str | None = None


class HeroData(BaseModel):
    title: str
    greeting: str
    tagline: str
    cta_label: str
    cta_href: str
    photo_src: str
    photo_alt: str
    chips: list[FloatingChip]


class AboutData(BaseModel):
    heading: str
    bio: str
    cta_label: str
    cta_href: str
    bar_heights: list[int]


class SkillItem(BaseModel):
    number: str
    title: str
    description: str


class ExperienceItem(BaseModel):
    role: str
    company: str
    period: str
    location: str
    summary: str
    highlights: list[str]


class ProjectStat(BaseModel):
    value: str
    label: str


class ProjectItem(BaseModel):
    number: str
    category: str
    title: str
    stat: ProjectStat
    highlights: list[str]
    tags: list[str]
    chart_data: list[int]


class EducationItem(BaseModel):
    degree: str
    institution: str
    year: str


class CertificationItem(BaseModel):
    title: str
    issuer: str
    year: str


class ContactLink(BaseModel):
    label: str
    href: str


class ContactData(BaseModel):
    heading: str
    email: str
    links: list[ContactLink]
    portfolio_handle: str
    location_line: str


class PortfolioResponse(BaseModel):
    nav: list[NavItem]
    hero: HeroData
    marquee_skills: list[str]
    about: AboutData
    skills: list[SkillItem]
    experience: list[ExperienceItem]
    projects: list[ProjectItem]
    education: list[EducationItem]
    certifications: list[CertificationItem]
    achievements: list[str]
    contact: ContactData


class HealthResponse(BaseModel):
    status: str
    service: str
