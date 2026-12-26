"""He file kay karta: fakt career chi mahiti (data).
Pratyek career sathi skills, roadmap, free course links aani projects.
Course mhanje {title, url, source} — url var click kela ki free course open hoto.
Ikde logic nahi, fakt list ahe — navin career add karaycha asel
tar ikde ek entry takaychi.
"""

# Pratyek career sathi lagnaare skills, roadmap steps, courses, projects.
CAREERS = {
    "AI/ML Engineer": {
        "skills": [
            "Python",
            "NumPy",
            "Pandas",
            "Statistics",
            "Machine Learning",
            "Deep Learning"
        ],
        "roadmap": [
            "Python",
            "NumPy & Pandas",
            "Statistics",
            "Machine Learning"
        ],
        "courses": [
            {
                "title": "Python Tutorial (official docs)",
                "url": "https://docs.python.org/3/tutorial/",
                "source": "Python.org"
            },
            {
                "title": "Pandas Course",
                "url": "https://www.kaggle.com/learn/pandas",
                "source": "Kaggle Learn"
            },
            {
                "title": "Statistics and Probability",
                "url": "https://www.khanacademy.org/math/statistics-probability",
                "source": "Khan Academy"
            },
            {
                "title": "Intro to Machine Learning",
                "url": "https://www.kaggle.com/learn/intro-to-machine-learning",
                "source": "Kaggle Learn"
            }
        ],
        "projects": [
            "Build a Python calculator",
            "Analyze a student dataset",
            "Create a statistics report",
            "Build a simple prediction model"
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python",
            "SQL",
            "Statistics",
            "Pandas",
            "Machine Learning",
            "Data Visualization"
        ],
        "roadmap": [
            "Python for data analysis",
            "Pandas & SQL",
            "Statistics",
            "Machine Learning"
        ],
        "courses": [
            {
                "title": "Python Course",
                "url": "https://www.kaggle.com/learn/python",
                "source": "Kaggle Learn"
            },
            {
                "title": "Intro to SQL",
                "url": "https://www.kaggle.com/learn/intro-to-sql",
                "source": "Kaggle Learn"
            },
            {
                "title": "Statistics and Probability",
                "url": "https://www.khanacademy.org/math/statistics-probability",
                "source": "Khan Academy"
            },
            {
                "title": "Intro to Machine Learning",
                "url": "https://www.kaggle.com/learn/intro-to-machine-learning",
                "source": "Kaggle Learn"
            }
        ],
        "projects": [
            "Data cleaning project",
            "Analyze a public dataset",
            "Statistical analysis report",
            "Build a prediction model"
        ]
    },

    "Data Analyst": {
        "skills": [
            "Excel",
            "SQL",
            "Python",
            "Statistics",
            "Power BI",
            "Data Visualization"
        ],
        "roadmap": [
            "Excel",
            "SQL",
            "Statistics",
            "Power BI"
        ],
        "courses": [
            {
                "title": "Excel Tutorial",
                "url": "https://www.w3schools.com/excel/",
                "source": "W3Schools"
            },
            {
                "title": "SQL Tutorial",
                "url": "https://www.w3schools.com/sql/",
                "source": "W3Schools"
            },
            {
                "title": "Statistics and Probability",
                "url": "https://www.khanacademy.org/math/statistics-probability",
                "source": "Khan Academy"
            },
            {
                "title": "Power BI Learning Path",
                "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi",
                "source": "Microsoft Learn"
            }
        ],
        "projects": [
            "Create a sales dashboard",
            "Database analysis",
            "Data insights report",
            "Interactive business dashboard"
        ]
    },

    "Full Stack Developer": {
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Node.js",
            "SQL",
            "Git"
        ],
        "roadmap": [
            "HTML & CSS",
            "JavaScript",
            "React",
            "Node.js & SQL"
        ],
        "courses": [
            {
                "title": "Responsive Web Design",
                "url": "https://www.freecodecamp.org/learn/2022/responsive-web-design/",
                "source": "freeCodeCamp"
            },
            {
                "title": "JavaScript Algorithms and Data Structures",
                "url": "https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures-v8/",
                "source": "freeCodeCamp"
            },
            {
                "title": "React Official Tutorial (Learn React)",
                "url": "https://react.dev/learn",
                "source": "React.dev"
            },
            {
                "title": "Back End Development and APIs",
                "url": "https://www.freecodecamp.org/learn/back-end-development-and-apis/",
                "source": "freeCodeCamp"
            }
        ],
        "projects": [
            "Build a portfolio website",
            "Build an interactive web app",
            "Build a React app",
            "Build a full-stack application"
        ]
    },

    "DevOps": {
        "skills": [
            "Linux",
            "Git",
            "Docker",
            "AWS",
            "CI/CD",
            "Kubernetes"
        ],
        "roadmap": [
            "Linux & Git",
            "Docker",
            "AWS",
            "CI/CD"
        ],
        "courses": [
            {
                "title": "Linux Journey",
                "url": "https://linuxjourney.com/",
                "source": "Linux Journey"
            },
            {
                "title": "Docker Get Started",
                "url": "https://docs.docker.com/get-started/",
                "source": "Docker Docs"
            },
            {
                "title": "AWS Skill Builder (free courses)",
                "url": "https://skillbuilder.aws/",
                "source": "AWS"
            },
            {
                "title": "GitHub Actions Documentation",
                "url": "https://docs.github.com/en/actions",
                "source": "GitHub Docs"
            }
        ],
        "projects": [
            "Create a Git-based project",
            "Containerize an application",
            "Deploy a web application",
            "Create a CI/CD pipeline"
        ]
    }
}
