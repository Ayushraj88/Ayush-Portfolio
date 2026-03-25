import re

def update_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Basics
    html = html.replace('<title>Udit Singh - Portfolio</title>', '<title>Ayush Raj - Portfolio</title>')
    html = html.replace('<span class="logo-text">US</span>', '<span class="logo-text">AR</span>')

    # 2. Skills Section
    skills_start = '<div class="skills-grid">'
    skills_end = '</section>'
    skills_new = '''<div class="skills-grid">
                <!-- Languages -->
                <div class="skill-category">
                    <h3 class="category-title">
                        <i class="fas fa-code"></i>
                        Languages & Frontend
                    </h3>
                    <div class="skill-items">
                        <div class="skill-card" data-skill="90">
                            <div class="skill-icon"><i class="fab fa-python"></i></div>
                            <h4>Python</h4>
                        </div>
                        <div class="skill-card" data-skill="85">
                            <div class="skill-icon"><i class="fas fa-database"></i></div>
                            <h4>SQL</h4>
                        </div>
                        <div class="skill-card" data-skill="80">
                            <div class="skill-icon"><i class="fab fa-java"></i></div>
                            <h4>Java</h4>
                        </div>
                        <div class="skill-card" data-skill="85">
                            <div class="skill-icon"><i class="fab fa-cuttlefish"></i></div>
                            <h4>C / C++</h4>
                        </div>
                        <div class="skill-card" data-skill="90">
                            <div class="skill-icon"><i class="fab fa-js"></i></div>
                            <h4>JavaScript</h4>
                        </div>
                        <div class="skill-card" data-skill="95">
                            <div class="skill-icon"><i class="fab fa-html5"></i></div>
                            <h4>HTML/CSS</h4>
                        </div>
                    </div>
                </div>

                <!-- Tools -->
                <div class="skill-category">
                    <h3 class="category-title">
                        <i class="fas fa-tools"></i>
                        Data Science & Visualization
                    </h3>
                    <div class="skill-items">
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-brain"></i></div>
                            <h4>Machine Learning</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-chart-pie"></i></div>
                            <h4>Power BI & Tableau</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-cubes"></i></div>
                            <h4>Pandas & NumPy</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-file-excel"></i></div>
                            <h4>Advanced Excel</h4>
                        </div>
                    </div>
                </div>

                <!-- Soft Skills -->
                <div class="skill-category">
                    <h3 class="category-title">
                        <i class="fas fa-brain"></i>
                        Tools & Soft Skills
                    </h3>
                    <div class="skill-items">
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fab fa-git-alt"></i></div>
                            <h4>Git</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-users"></i></div>
                            <h4>Team Player</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-lightbulb"></i></div>
                            <h4>Leadership</h4>
                        </div>
                        <div class="skill-card">
                            <div class="skill-icon"><i class="fas fa-sync-alt"></i></div>
                            <h4>Adaptability</h4>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>'''
    
    html = re.sub(r'<div class="skills-grid">.*?</div>\s*</section>', skills_new, html, flags=re.DOTALL)

    # 3. Projects Section
    projects_new = '''<div class="projects-grid">
                <div class="project-card">
                    <div class="project-image">
                        <div class="project-overlay">
                            <i class="fas fa-robot"></i>
                        </div>
                    </div>
                    <div class="project-content">
                        <h3 class="project-title">AI Story Generator</h3>
                        <div class="project-tech">
                            <span class="tech-tag">HTML</span>
                            <span class="tech-tag">CSS</span>
                            <span class="tech-tag">JavaScript</span>
                        </div>
                        <p class="project-description">
                            Web-based AI story generator using Gemini API to create genre-based stories. Features user input validation and an intuitive front-end experience for instant real-time narratives.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/Ayushraj88" class="project-link" target="_blank">
                                <i class="fab fa-github"></i>
                                View Project
                            </a>
                        </div>
                    </div>
                </div>

                <div class="project-card">
                    <div class="project-image">
                        <div class="project-overlay">
                            <i class="fas fa-chart-line"></i>
                        </div>
                    </div>
                    <div class="project-content">
                        <h3 class="project-title">Crime Detection & Trend Analysis</h3>
                        <div class="project-tech">
                            <span class="tech-tag">Python</span>
                            <span class="tech-tag">SQL</span>
                            <span class="tech-tag">Excel</span>
                        </div>
                        <p class="project-description">
                            Multi-year crime trend analysis across U.S. states to identify hotspots and seasonal patterns. Features comprehensive dashboards using time-based metrics and location-based heatmaps.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/Ayushraj88" class="project-link" target="_blank">
                                <i class="fab fa-github"></i>
                                View Project
                            </a>
                        </div>
                    </div>
                </div>

                <div class="project-card">
                    <div class="project-image">
                        <div class="project-overlay">
                            <i class="fas fa-shield-alt"></i>
                        </div>
                    </div>
                    <div class="project-content">
                        <h3 class="project-title">Fraud Transaction Analysis</h3>
                        <div class="project-tech">
                            <span class="tech-tag">Excel</span>
                            <span class="tech-tag">MySQL</span>
                            <span class="tech-tag">ODBC</span>
                        </div>
                        <p class="project-description">
                            Fraud analysis dashboard integrated with MySQL via ODBC for automated data extraction. Uncovers high-risk patterns using anomaly detection and interactive pivot visuals.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/Ayushraj88" class="project-link" target="_blank">
                                <i class="fab fa-github"></i>
                                View Project
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>'''
    
    html = re.sub(r'<div class="projects-grid">.*?</div>\s*</section>', projects_new, html, flags=re.DOTALL)

    # 4. Certifications
    certs_new = '''<div class="certifications-grid">
                <div class="cert-card">
                    <div class="cert-icon">
                        <i class="fas fa-certificate"></i>
                    </div>
                    <div class="cert-content">
                        <h3>Data Analytics Training</h3>
                        <p class="cert-issuer">W3Grads (Jun '25 - Jul '25)</p>
                    </div>
                    <div class="cert-badge">
                        <i class="fas fa-check-circle"></i>
                    </div>
                </div>
                <div class="cert-card">
                    <div class="cert-icon">
                        <i class="fas fa-certificate"></i>
                    </div>
                    <div class="cert-content">
                        <h3>Oracle AI Foundation Associate</h3>
                        <p class="cert-issuer">Oracle (Jan '26)</p>
                    </div>
                    <div class="cert-badge">
                        <i class="fas fa-check-circle"></i>
                    </div>
                </div>
                <div class="cert-card">
                    <div class="cert-icon">
                        <i class="fas fa-certificate"></i>
                    </div>
                    <div class="cert-content">
                        <h3>ChatGPT-4 Prompt Engineering</h3>
                        <p class="cert-issuer">Infosys (Aug '25)</p>
                    </div>
                    <div class="cert-badge">
                        <i class="fas fa-check-circle"></i>
                    </div>
                </div>
                <div class="cert-card">
                    <div class="cert-icon">
                        <i class="fas fa-certificate"></i>
                    </div>
                    <div class="cert-content">
                        <h3>Cloud Computing</h3>
                        <p class="cert-issuer">NPTEL (Dec '25)</p>
                    </div>
                    <div class="cert-badge">
                        <i class="fas fa-check-circle"></i>
                    </div>
                </div>
                <div class="cert-card">
                    <div class="cert-icon">
                        <i class="fas fa-certificate"></i>
                    </div>
                    <div class="cert-content">
                        <h3>Data Analytics Job Simulation</h3>
                        <p class="cert-issuer">Deloitte (Dec '25)</p>
                    </div>
                    <div class="cert-badge">
                        <i class="fas fa-check-circle"></i>
                    </div>
                </div>
            </div>
        </div>
    </section>'''
    
    html = re.sub(r'<div class="certifications-grid">.*?</div>\s*</section>', certs_new, html, flags=re.DOTALL)

    # 5. Achievements / Education
    achieve_new = '''<h2 class="section-title">Education & Activities</h2>
            <div class="achievements-content">
                <div class="achievement-card">
                    <div class="achievement-icon">
                        <i class="fas fa-graduation-cap"></i>
                    </div>
                    <div class="achievement-details">
                        <h3 class="achievement-title">B.Tech in Computer Science and Engineering</h3>
                        <p class="achievement-description">
                            Lovely Professional University, Phagwara, Punjab (Aug 2023 - Present) | Current CGPA: 7.53
                        </p>
                        <div class="achievement-tags">
                            <span class="tag">Education</span>
                            <span class="tag">Engineering</span>
                        </div>
                    </div>
                </div>
                <!-- High School -->
                <div class="achievement-card" style="margin-top: 20px;">
                    <div class="achievement-icon">
                        <i class="fas fa-school"></i>
                    </div>
                    <div class="achievement-details">
                        <h3 class="achievement-title">+2 High School</h3>
                        <p class="achievement-description">
                            Jaynagar, Bihar (Apr 2021 - Mar 2022) | Percentage: 82.6%
                        </p>
                        <div class="achievement-tags">
                            <span class="tag">Intermediate</span>
                        </div>
                    </div>
                </div>
                <div class="achievement-card" style="margin-top: 20px;">
                    <div class="achievement-icon">
                        <i class="fas fa-trophy"></i>
                    </div>
                    <div class="achievement-details">
                        <h3 class="achievement-title">Hackathon Participant</h3>
                        <p class="achievement-description">
                            Participated in Hackathon organized by LPU Student Organization (Mar 2024). Demonstrated teamwork and problem-solving skills to build efficient solutions.
                        </p>
                        <div class="achievement-tags">
                            <span class="tag">Hackathon</span>
                            <span class="tag">Teamwork</span>
                            <span class="tag">Coding</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>'''
    
    html = re.sub(r'<h2 class="section-title">Achievements</h2>.*?</div>\s*</section>', achieve_new, html, flags=re.DOTALL)

    # 6. Remove Video editing
    html = re.sub(r'<!-- Video Editing Section -->.*?<!-- Contact Section -->', '<!-- Contact Section -->', html, flags=re.DOTALL)

    # 7. Contacts Update
    html = html.replace('uditishere411@gmail.com', 'ayushraj140688@gmail.com')
    html = html.replace('+91 9334587371', '+91 8863015617')
    html = html.replace('+919334587371', '+918863015617')
    html = html.replace('https://www.linkedin.com/in/udit-singh-92b0802b4', 'https://www.linkedin.com/in/ayushraji/')
    html = html.replace('Udit\n                                    Singh', 'Ayush Raj')
    html = html.replace('https://github.com/UditSingh04', 'https://github.com/Ayushraj88')
    html = html.replace('UditSingh04', 'Ayushraj88')
    
    # 8. Footer
    html = html.replace('&copy; 2024 Udit Singh. All rights reserved.', '&copy; 2024 Ayush Raj. All rights reserved.')

    # 9. CV Modal
    html = html.replace('<h3>Udit Singh - Resume</h3>', '<h3>Ayush Raj - Resume</h3>')
    html = html.replace('Udit_Singh_CV.pdf', 'Ayush_Raj_CV.pdf')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

if __name__ == '__main__':
    update_html()
