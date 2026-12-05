from models import (
    AboutData,
    ContactData,
    ContactLink,
    FloatingChip,
    HeroData,
    NavItem,
    PortfolioResponse,
    ProjectItem,
    ProjectStat,
    SkillItem,
)

PORTFOLIO_DATA = PortfolioResponse(
    nav=[
        NavItem(label="About", href="#about"),
        NavItem(label="Skills", href="#sv"),
        NavItem(label="Projects", href="#pr"),
        NavItem(label="Contact", href="#ct"),
    ],
    hero=HeroData(
        title="Hafis Mohamed -- Data Analyst",
        greeting="Hi, i'm hafis",
        tagline="a data analyst turning raw numbers into clear decisions",
        cta_label="Contact Me",
        cta_href="#ct",
        photo_src="c pic-clean.png",
        photo_alt="Portrait of Hafis Mohamed",
        chips=[
            FloatingChip(label="Power BI", left="6%", top="38%"),
            FloatingChip(
                label="SQL",
                right="6%",
                top="52%",
                animation_delay="-2s",
            ),
        ],
    ),
    marquee_skills=[
        "Power BI",
        "SQL",
        "Python",
        "Excel",
        "Tableau",
        "DAX",
        "Pandas",
        "NumPy",
        "ETL",
        "KPIs",
        "EDA",
        "Power Query",
        "Dashboards",
        "Data Modeling",
        "Statistics",
        "Storytelling",
        "Jupyter",
        "CTEs",
        "Trend Analysis",
        "Reporting",
        "Data Cleaning",
    ],
    about=AboutData(
        heading="About me",
        bio=(
            "Data Analyst based in Abu Dhabi with hands-on experience in Power BI, "
            "SQL, Excel and Python. I build data models, ETL workflows and KPI "
            "dashboards that turn raw datasets into business insights. IBM and "
            "Google certified, and looking for a Data Analyst role in Bengaluru. "
            "Let's find the story in your data!"
        ),
        cta_label="Contact Me",
        cta_href="#ct",
        bar_heights=[45, 75, 55, 100],
    ),
    skills=[
        SkillItem(
            number="01",
            title="BI & Visualization",
            description=(
                "Power BI, Tableau, DAX, Power Query, Power Pivot, dashboard "
                "design and data storytelling that makes numbers easy to act on."
            ),
        ),
        SkillItem(
            number="02",
            title="SQL & Python",
            description=(
                "Joins, subqueries, window functions and CTEs in SQL, plus "
                "Pandas, NumPy and Jupyter Notebooks for cleaning and exploration."
            ),
        ),
        SkillItem(
            number="03",
            title="Data Analysis",
            description=(
                "Data cleaning and transformation, modeling, ETL processes, KPI "
                "development, statistical and trend analysis, and EDA."
            ),
        ),
        SkillItem(
            number="04",
            title="Microsoft Excel",
            description=(
                "Pivot tables, Power Query, advanced formulas, data validation "
                "and interactive dashboards."
            ),
        ),
        SkillItem(
            number="05",
            title="Reporting",
            description=(
                "Business problem solving, stakeholder reporting and clear "
                "communication of insights to non-technical teams."
            ),
        ),
    ],
    projects=[
        ProjectItem(
            number="01",
            category="Power BI, Power Query, DAX",
            title="UK Road Accident Analysis",
            stat=ProjectStat(
                value="12-18%",
                label="higher accident rates in poor road conditions",
            ),
            tags=["Data Modeling", "DAX KPIs", "Drill-down"],
            chart_data=[40, 70, 55, 90, 65, 80, 50],
        ),
        ProjectItem(
            number="02",
            category="Power BI, Microsoft Excel",
            title="COVID-19 Impact on Student Lifestyle",
            stat=ProjectStat(
                value="25-35%",
                label="increase in daily screen time",
            ),
            tags=["Survey data", "Correlation", "Trend reports"],
            chart_data=[35, 45, 60, 75, 85, 70, 90],
        ),
        ProjectItem(
            number="03",
            category="Laravel, Vue.js, REST APIs",
            title="E-commerce Web App (Ucpro)",
            stat=ProjectStat(
                value="-80%",
                label="login-related errors after auth rebuild",
            ),
            tags=["Laravel MVC", "Eloquent ORM", "Vue.js"],
            chart_data=[90, 70, 55, 40, 30, 22, 18],
        ),
    ],
    contact=ContactData(
        heading="Contact",
        email="hafispmh755@gmail.com",
        links=[
            ContactLink(label="+91 9074915516", href="tel:+919074915516"),
            ContactLink(
                label="LinkedIn",
                href="https://linkedin.com/in/hafis-mohamed-p",
            ),
        ],
        location_line="Hafis Mohamed \u00b7 Abu Dhabi, UAE",
    ),
)
