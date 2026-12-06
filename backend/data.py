from models import (
    AboutData,
    CertificationItem,
    ContactData,
    ContactLink,
    EducationItem,
    ExperienceItem,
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
        NavItem(label="Experience", href="#exp"),
        NavItem(label="Projects", href="#pr"),
        NavItem(label="Contact", href="#ct"),
    ],
    hero=HeroData(
        title="Hafis Mohamed -- Data Analyst",
        greeting="Hi, i'm hafis",
        tagline="data analyst delivering accurate, data-driven business insights",
        cta_label="Contact Me",
        cta_href="#ct",
        photo_src="/photo.webp",
        photo_alt="Portrait of Hafis Mohamed",
        chips=[
            FloatingChip(label="Power BI", left="6%", top="38%"),
            FloatingChip(
                label="SQL & Python",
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
        "Tableau",
        "DAX",
        "Power Query",
        "Pandas",
        "NumPy",
        "MySQL",
        "Excel",
        "Star Schema",
        "ETL",
        "KPIs",
        "EDA",
        "RFM Analysis",
        "Cohort Analysis",
        "Hypothesis Testing",
        "XLOOKUP",
        "Laravel",
        "Vue.js",
        "REST APIs",
    ],
    about=AboutData(
        heading="About me",
        bio=(
            "Dedicated and detail-oriented Data Analyst with 2 years of experience "
            "in software development and relational database management, and "
            "experience across end-to-end analytics projects in retail, e-commerce, "
            "banking, HR, and real estate. Experienced in data cleaning, data "
            "transformation, data modeling, ETL processes, KPI development, and "
            "interactive dashboard design using Power BI, DAX, Power Query, and "
            "Tableau. Proficient in SQL (joins, subqueries, window functions, CTEs), "
            "Python (Pandas, NumPy), Advanced Excel, exploratory data analysis (EDA), "
            "statistical analysis, and trend analysis. Successfully completed the "
            "IBM Data Analyst and Google Data Analytics Professional Certificates, "
            "with a strong commitment to delivering accurate, data-driven insights "
            "that support business decision-making."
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
                "Power BI, Tableau, DAX, Power Query, Power Pivot, Interactive "
                "Dashboards, Dashboard Design, Data Storytelling, Drill-Through "
                "Reports, Slicers."
            ),
        ),
        SkillItem(
            number="02",
            title="Programming & Databases",
            description=(
                "SQL (Joins, Subqueries, Window Functions, CTEs, Aggregations, "
                "Query Optimization), Python (Pandas, NumPy), MySQL, Jupyter Notebooks."
            ),
        ),
        SkillItem(
            number="03",
            title="Data Analysis",
            description=(
                "Data Cleaning, Data Transformation, Data Modeling, Star Schema, "
                "ETL Processes, KPI Development, Exploratory Data Analysis (EDA), "
                "Trend Analysis, Cohort Analysis, RFM Analysis, Customer Segmentation."
            ),
        ),
        SkillItem(
            number="04",
            title="Statistics",
            description=(
                "Descriptive Statistics, Correlation Analysis, Hypothesis Testing, "
                "Statistical Analysis, Data Validation."
            ),
        ),
        SkillItem(
            number="05",
            title="Microsoft Excel",
            description=(
                "PivotTables, Power Query, Advanced Formulas, XLOOKUP, Data "
                "Validation, Conditional Formatting, Excel Dashboards."
            ),
        ),
        SkillItem(
            number="06",
            title="Web Development",
            description=(
                "PHP, Laravel, Vue.js, Eloquent ORM, RESTful APIs, MVC Architecture."
            ),
        ),
        SkillItem(
            number="07",
            title="Tools",
            description="Git, GitHub, Postman, VS Code, Microsoft Office.",
        ),
        SkillItem(
            number="08",
            title="Business & Reporting",
            description=(
                "Business Problem Solving, Stakeholder Reporting, Requirement "
                "Gathering, Insight Communication, Data-Driven Decision-Making."
            ),
        ),
        SkillItem(
            number="09",
            title="Soft Skills",
            description=(
                "Analytical Thinking, Attention to Detail, Problem Solving, Team "
                "Collaboration, Time Management, Adaptability."
            ),
        ),
    ],
    experience=[
        ExperienceItem(
            role="PHP Laravel Developer (Junior Developer)",
            company="Ucpro",
            period="Mar 2024 - Apr 2026",
            location="Remote, Bengaluru, Karnataka",
            summary="2 years of PHP and Laravel experience",
            highlights=[
                "Reduced login-related errors by 80% by engineering secure authentication, authorization, and user-management workflows in PHP and Laravel using middleware, form request validation, and role-based access control.",
                "Delivered a full-stack e-commerce web application by integrating a Laravel backend with a Vue.js frontend in a collaborative Agile team, covering product catalog, cart, checkout, and order management modules.",
                "Ensured reliable data flow between the database and the application by building and maintaining backend components using Laravel MVC architecture, Eloquent ORM, and RESTful APIs.",
                "Improved data integrity and query performance by designing MySQL schemas, writing migrations and seeders, defining Eloquent relationships, and optimizing SQL queries.",
                "Accelerated frontend-backend integration by developing JSON REST APIs and validating endpoints with Postman and API testing.",
                "Supported application features and reporting needs by querying, validating, and cleaning relational data using Eloquent ORM and SQL.",
                "Improved code quality and release reliability by debugging production issues, performing code reviews, and managing source control with Git and GitHub.",
                "Translated business requirements into working features by collaborating with designers, QA, and product stakeholders in sprint planning and Agile stand-ups.",
            ],
        )
    ],
    projects=[
        ProjectItem(
            number="01",
            category="Power BI, SQL, DAX, Excel",
            title="Retail Sales Performance Analysis",
            stat=ProjectStat(
                value="62%",
                label="of total revenue from top 5 categories; 30% faster refresh across 500K+ records",
            ),
            highlights=[
                "Identified top 5 product categories contributing 62% of total revenue and flagged a 14% decline in underperforming regions via interactive Power BI dashboards.",
                "Cleaned and modeled 500K+ transactional records using SQL and Power Query into a star-schema model, cutting refresh time by 30%.",
                "Enabled data-driven inventory and promotion decisions by tracking sales, profit margin, and YoY growth KPIs.",
            ],
            tags=["Star Schema", "DAX Measures", "Drill-through"],
            chart_data=[45, 72, 60, 92, 68, 84, 78],
        ),
        ProjectItem(
            number="02",
            category="Python, Pandas, SQL, Tableau",
            title="Customer Churn Analysis",
            stat=ProjectStat(
                value="22%",
                label="churn rate uncovered across 10K+ customer records",
            ),
            highlights=[
                "Analyzed 10K+ customer records to uncover a 22% churn rate, identifying contract type and support tickets as top drivers.",
                "Built Tableau dashboards with cohort analysis and retention KPIs for targeted retention strategies.",
                "Handled missing values, outliers, and duplicates with Python and Pandas prior to modeling.",
            ],
            tags=["Cohort Analysis", "EDA", "Retention KPIs"],
            chart_data=[80, 66, 58, 49, 41, 35, 22],
        ),
        ProjectItem(
            number="03",
            category="SQL, Excel, Power BI",
            title="E-Commerce Customer Behavior Analysis",
            stat=ProjectStat(
                value="55%",
                label="of total revenue generated by top 18% RFM customer segment",
            ),
            highlights=[
                "Segmented customers with RFM analysis using SQL window functions and CTEs, finding 18% of customers drove 55% of revenue.",
                "Built Power BI dashboards tracking conversion rate, average order value, and repeat purchase rate, surfacing a 20% checkout drop-off.",
                "Recommended targeted retention and checkout improvements from purchase frequency, LTV, and cart abandonment trends.",
            ],
            tags=["RFM Analysis", "Window Functions", "CTEs"],
            chart_data=[30, 48, 62, 74, 88, 70, 95],
        ),
        ProjectItem(
            number="04",
            category="Excel, Power BI, Statistics",
            title="HR Attrition and Employee Performance Analysis",
            stat=ProjectStat(
                value="16%",
                label="attrition rate driven by overtime and low job satisfaction",
            ),
            highlights=[
                "Quantified a 16% attrition rate and pinpointed overtime and low job satisfaction as key contributors using PivotTables, Power Query, and DAX.",
                "Applied correlation analysis and hypothesis testing across salary band, tenure, and attrition in an interactive Power BI report.",
                "Built KPI views for headcount, department attrition, and average tenure to support workforce planning.",
            ],
            tags=["Hypothesis Testing", "PivotTables", "DAX"],
            chart_data=[42, 55, 68, 82, 64, 52, 46],
        ),
        ProjectItem(
            number="05",
            category="SQL, Power BI, Excel",
            title="Banking Loan Default Risk Analysis",
            stat=ProjectStat(
                value="9-15%",
                label="higher default rate in high-risk borrower segments",
            ),
            highlights=[
                "Identified high-risk borrower segments with a 9% to 15% higher default rate using SQL joins, subqueries, and aggregations.",
                "Designed a Power BI dashboard with DAX KPIs (default rate, approval rate, average loan amount) and region/loan-type drill-downs.",
                "Compared default patterns across income bands, loan purposes, and credit scores to support credit risk decisions.",
            ],
            tags=["SQL Joins", "Risk KPIs", "Drill-down"],
            chart_data=[34, 46, 58, 76, 84, 91, 65],
        ),
        ProjectItem(
            number="06",
            category="Python, SQL, Tableau",
            title="Food Delivery Analytics (Swiggy/Zomato Style)",
            stat=ProjectStat(
                value="+27%",
                label="delivery delays during weekends & rain across 100K+ orders",
            ),
            highlights=[
                "Analyzed 100K+ order records to identify peak-hour demand patterns and a 27% spike in delays on weekends and rainy days.",
                "Built Tableau dashboards visualizing delivery time, restaurant ratings, and cancellation trends.",
                "Identified operational bottlenecks across delivery zones, order volume, and cancellation reasons.",
            ],
            tags=["Peak-Hour Trends", "Tableau", "Bottlenecks"],
            chart_data=[40, 58, 74, 95, 88, 67, 82],
        ),
        ProjectItem(
            number="07",
            category="Python, SQL, Power BI",
            title="UAE Real Estate Market Analysis",
            stat=ProjectStat(
                value="19%",
                label="price gap between top-demand and low-demand areas (50K+ listings)",
            ),
            highlights=[
                "Analyzed 50K+ property listing records using Python, Pandas, and SQL to uncover price trends and a 19% demand price gap.",
                "Built Power BI dashboards with DAX measures for price per sq. ft., rental yield, and listing volume by emirate, area, and property type.",
                "Supported investment and pricing decisions by comparing price trends and rental yields across locations.",
            ],
            tags=["Price / Sq. Ft.", "Rental Yield", "DAX Measures"],
            chart_data=[48, 60, 72, 68, 84, 90, 96],
        ),
    ],
    education=[
        EducationItem(
            degree="Bachelor of Technology (B.Tech), Information Technology",
            institution="MES College of Engineering, Kuttippuram (APJ Abdul Kalam Technological University)",
            year="2023",
        )
    ],
    certifications=[
        CertificationItem(
            title="IBM Data Analyst Professional Certificate",
            issuer="Coursera",
            year="2026",
        ),
        CertificationItem(
            title="Google Data Analytics Professional Certificate",
            issuer="Coursera",
            year="2026",
        ),
    ],
    achievements=[
        "Completed 7 end-to-end analytics projects using Power BI, Tableau, SQL, Python, and Excel.",
        "Earned IBM and Google Data Analytics certifications in 2026, strengthening SQL and visualization skills.",
        "Reduced login errors by 80% and delivered a full-stack e-commerce application as a PHP Laravel Developer.",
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
        portfolio_handle="Portfolio: hafismohamed725",
        location_line="Hafis Mohamed \u00b7 Abu Dhabi, UAE",
    ),
)
