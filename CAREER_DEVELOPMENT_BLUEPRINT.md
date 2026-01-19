# Career Development Assistant - Project Blueprint

## 1. Project Overview

**Name:** CareerAI / PathFinder / NextMove

**Core Value Proposition:**
AI-powered career assistant that analyzes your actual background (resume, projects, feedback, market data) and generates personalized career roadmaps, job recommendations, and negotiation strategies.

**Target Users:**
- Software engineers changing jobs (₹20-100L salary range)
- Career switchers (different field entirely)
- Professionals seeking promotions
- People considering career pivots
- MBA graduates planning first role
- Senior professionals planning exit/sabbatical

**Why This Works:**
- **Emotional high-stakes**: Job choice affects ₹30L+ salary decisions (people WANT accuracy)
- **Personalization is critical**: Same advice doesn't work for everyone
- **Can't be generic**: Resume analysis requires context
- **ChatGPT fails**: Can't reliably analyze actual resumes + match to jobs
- **Viral potential**: "AI found me a ₹80L job" is highly shareable
- **Repeatable revenue**: Job search = once every 3-5 years, but building side projects for visibility = ongoing

---

## 2. Data Architecture

### **2.1 Data Sources Structure**

```
documents/
├── career_frameworks/
│   ├── engineering_career_paths.txt    (IC, management, PM tracks)
│   ├── skill_progression_by_level.txt  (Junior→Senior→Staff roles)
│   ├── career_transition_guides.txt    (Backend→Frontend, Eng→PM, etc.)
│   └── industry_benchmarks.txt         (Growth rates, salary ranges)
├── job_market_data/
│   ├── tech_company_profiles.txt       (FAANG, startup culture, growth)
│   ├── job_description_patterns.txt    (What each role actually needs)
│   ├── skill_demand_analysis.txt       (Which skills are hot in 2025-26)
│   └── remote_vs_onsite_trends.txt     (Hybrid, fully remote growth)
├── salary_intelligence/
│   ├── engineering_salary_ranges.txt   (By level, location, company type)
│   ├── negotiation_tactics.txt         (What succeeded, what didn't)
│   ├── equity_compensation_guide.txt   (Stock options evaluation)
│   └── cost_of_living_adjustment.txt   (Bangalore vs Pune vs remote)
├── skill_assessment/
│   ├── distributed_systems_skills.txt  (What it means, progression path)
│   ├── frontend_skills_guide.txt
│   ├── product_management_skills.txt
│   ├── leadership_skills_guide.txt
│   └── soft_skills_assessment.txt      (Communication, ownership, etc.)
├── job_matching/
│   ├── startup_vs_faang_comparison.txt (Trade-offs, growth trajectory)
│   ├── role_requirements_database.txt  (Senior Eng at Amazon vs Google)
│   └── role_fit_criteria.txt           (Who succeeds in which roles)
└── promotion_readiness/
    ├── staff_engineer_criteria.txt     (What it takes to reach staff level)
    ├── engineering_manager_guide.txt   (Transition from IC to management)
    ├── tech_lead_checklist.txt
    └── principal_engineer_path.txt
```

### **2.2 Data Collection (Free Sources)**

**Job Market Data:**
- LinkedIn job postings (public postings can be scraped)
- Company career pages
- Glassdoor reviews + salary data
- Levels.fyi database (crowdsourced salary + role progression)
- GitHub trending (what skills are in demand)

**Salary Intelligence:**
- Levels.fyi crowdsourced data
- Blind.com salary threads (verified employees)
- PayScale, Glassdoor salary reports
- Public equity data (stock option value calculations)

**Career Frameworks:**
- Amazon's Career Choice program documentation
- Google's engineering levels (partially public)
- Stripe's engineering principles
- Y Combinator startup advice
- 80,000 Hours career guides

**Example Database Entry:**

```
Role: Senior Backend Engineer at Amazon

Level: L6 (Senior SDE)
Years of Experience: 5-7
Base Salary Range: ₹30-50L (depending on location/experience)
Stock Options: ₹50-100L over 4 years
Sign-on Bonus: ₹5-10L

Required Skills:
- System design (distributed systems, databases, caching)
- Leadership: mentoring juniors, driving initiatives
- Scale thinking: designing for millions of users
- AWS deep knowledge (EC2, RDS, Lambda, DynamoDB)
- Java/C++ proficiency

Nice-to-Have:
- Previous leadership experience
- Open source contributions
- Papers published

Interview Structure:
- Phone screen (45 min, behavioral + systems)
- Online coding (90 min, hard problem)
- Bar raiser round (60 min, system design + deep dive)
- Leadership round (45 min, how you influence)

Typical Questions:
- "Design a payment system handling 10k TPS"
- "Tell me about a time you influenced someone"
- "How would you debug a production issue?"

Success Rate by Skill:
- System design: 85% weight
- Leadership: 10% weight
- Coding: 5% weight

Career Growth After This Role:
- L7 Principal Engineer (3-5 years typical)
- Engineering Manager track (2-3 years)

Challenges:
- High volume of meetings (can be political)
- On-call responsibilities
- Pressure to mentor others while delivering

Negotiation Leverage:
- If you have competing offers, use them
- Equity vests over 4 years (ask about acceleration)
- Stock price expected to grow (factor into total comp)
- Historical data: 40% of offers negotiated up by 10-20%
```

---

## 3. Architecture & RAG Workflow

### **3.1 System Components**

```
User Input (Resume, Goals, etc.)
           ↓
    [Document Loader]
    - Chunks resume into sections (experience, skills, projects)
    - Chunks user's goals/preferences
    - Chunks feedback/reviews they provide
           ↓
    [Vector Store - ChromaDB]
    - Stores user's resume/projects
    - Stores job market database (job descriptions, company profiles)
    - Stores salary intelligence data
    - Stores skill progression frameworks
           ↓
    [Semantic Search + Retrieval]
    - User asks "What's my next role?" 
    - System retrieves: Similar career paths, job market data, 
      salary ranges for their level
           ↓
    [Prompt Engineering - Gemini 2.5-flash-lite]
    - Context: User's skills + experience + market data + job options
    - Generates: Personalized career roadmap
           ↓
    User Receives Career Advice
```

### **3.2 Four Core RAG Workflows**

**Workflow 1: Resume Analysis & Profile Generation**
```
Input: User uploads resume (PDF/text)

RAG Retrieval:
- Extracts: Years of experience, skills, companies, projects
- Retrieves: Career progression frameworks for their field
- Retrieves: Skill demand analysis (which skills are valuable now)
- Retrieves: Salary benchmarks for their level/experience

Processing:
- "Your resume shows 6 years experience, backend focus, 
  led 2 teams → You're at Senior Engineer level"
- "Strong skills: Distributed systems, Kafka. Weak skills: 
  Frontend, product thinking"
- "You're in top 20% for system design experience"
- "Market value: ₹50-75L for your level in Bangalore"

Output: Personalized career profile with strengths, weaknesses, market value
```

**Workflow 2: Job Matching & Personalized Recommendations**
```
Input: User selects "Find my next job" + specifies preferences 
       (growth, salary, learning, company culture)

RAG Retrieval:
- Analyze user's resume (extracted skills, experience)
- Retrieve job market data (what roles need what skills)
- Retrieve company profiles (growth, culture, learning opportunity)
- Retrieve salary data (what they could earn in each role)
- Retrieve role requirements (success criteria)

Matching Logic:
- Score match: How well your skills fit each role (1-100)
- Growth potential: How much you'd learn in 2 years
- Salary ceiling: What you could earn in this role long-term
- Culture fit: Based on your preferences and feedback

Output: Top 10 roles ranked with:
- Match score
- Why recommended ("Your system design skills perfectly fit this role")
- Growth trajectory ("This role leads to Principal Engineer in 4 years")
- Salary potential ("You could earn ₹1.2Cr total comp in 3 years here")
- Interview difficulty ("Hard system design round, easy behavioral")
```

**Workflow 3: Skill Gap Analysis & Learning Path**
```
Input: User selects target role (e.g., "Staff Engineer at Stripe")

RAG Retrieval:
- Current skills from resume
- Retrieve: Target role requirements
- Retrieve: Skill progression path (how to go from A to B)
- Retrieve: Learning resources, project ideas
- Retrieve: Timeline benchmarks

Analysis:
- Current: Distributed systems ✓, Leadership ✗, System design ✓
- Target: All of above + Product thinking, 0-1 mentoring, Influence

Gap Analysis:
- Missing: Leadership experience (need to manage 3+ people)
- Weak: Product thinking (need to ship customer-focused features)
- Action plan:
  1. Next role: Senior Engineer with tech lead responsibilities (1 year)
  2. Develop: Product sense (read product blogs, attend PM syncs)
  3. Side project: Build something users want (2-3 people team)
  4. Result: Ready for Staff Engineer in 2 years

Output: Personalized 2-year roadmap with milestones
```

**Workflow 4: Salary Negotiation Intelligence**
```
Input: User receives job offer
       "SDE2 at Google, ₹35L base + ₹30L stocks + ₹5L bonus"

RAG Retrieval:
- User's profile (experience, skills, competing offers if any)
- Retrieve: Google's typical salary ranges for SDE2
- Retrieve: What percentage negotiate + how much they gain
- Retrieve: Negotiation tactics that succeeded
- Retrieve: Market comparison (what other companies pay)
- Retrieve: Equity evaluation (Google stock expected growth)

Analysis:
- Google SDE2: Typical ₹35-45L base, ₹40-60L equity
- Your offer: Base is 50th percentile, equity is low (25th percentile)
- Market comp: Amazon is paying ₹45L base for similar role
- Negotiation leverage: If you have another offer, mention it
- Expected outcome: 15-20% increase likely

Output: Negotiation script
"I appreciate the offer. Based on market data, SDE2 at Google 
typically offers ₹40L base and ₹50L equity. Given my experience 
with [specific wins], can we discuss increasing the equity to match 
market rates? I also have an offer from Amazon at ₹45L base which 
is a comparable opportunity."
```

---

## 4. Feature Breakdown

### **Feature 1: Resume Upload & Profile Generation**
```
User Journey:
1. Click "Get Career Assessment"
2. Upload resume (PDF/text/LinkedIn)
3. Optionally: Upload performance reviews, project descriptions
4. System analyzes and shows:
   - Career level assessment (Junior/Senior/Staff/Principal)
   - Top 5 skills (ranked by value in market)
   - Skill gaps (what's missing for next level)
   - Market value (salary range)
   - Growth trajectory (where you could go in 3/5/10 years)

5. Can download "Career Profile" document
```

**Implementation Prompt:**
```
"Create a Streamlit form that:
1. Accepts resume upload (PDF, DOCX, TXT)
2. Uses Gemini to extract: experience, skills, companies, roles
3. Uses RAG to analyze:
   - Career level (compared against frameworks)
   - Skill assessment (each skill's market value)
   - Experience relevance (what matters in 2025-26)
4. Shows results in cards:
   - 'You're at Senior Engineer level'
   - 'Your top skills: Distributed Systems (A tier), Leadership (B tier)'
   - 'Market value: ₹50-70L for your profile'
   - 'Growth potential: Could reach Staff Engineer in 3 years'
5. Button: 'Find My Next Job' or 'Plan My Growth'"
```

### **Feature 2: Job Matching & Recommendations**
```
Workflow:
1. User selects preferences:
   - Company type (FAANG, startup, scale-up, deep-tech)
   - Role focus (Backend, Full-stack, Platform, PM, Manager)
   - Priority (Growth learning, salary, stability, work-life balance)
   - Location (Bangalore, remote, willing to relocate)

2. System generates personalized matches:
   - "Senior Backend Engineer at Stripe" (95% match)
   - "Staff Engineer at Uber" (88% match)
   - "Tech Lead at Flipkart" (85% match)

3. For each job:
   - Why recommended (specific to YOUR skills)
   - Growth potential (what you'd learn)
   - Salary potential (base + equity trajectory)
   - Interview difficulty (candor about hard parts)
   - Company culture insights (Glassdoor patterns)
```

**Implementation Prompt:**
```
"Create a job matching interface with:
1. Preference selector (company type, role, priority)
2. Analysis: Compare user's resume against job requirements
3. Ranking: Match score (1-100) based on:
   - Skill overlap
   - Experience level fit
   - Growth trajectory alignment
4. Results cards showing:
   - Job title + company
   - Match score + why recommended
   - Salary potential ('₹50-70L base + ₹60L equity')
   - Growth path ('Lead to Principal in 4 years')
   - Interview difficulty ('Medium-Hard system design')
5. Click for details: Full job analysis, similar roles
6. Button: 'Start Interview Prep for This Role'
   OR 'Analyze Skill Gaps for This Role'"
```

### **Feature 3: Skill Gap & Learning Path**
```
Workflow:
1. User selects target role (from recommendations or custom)
2. System shows:
   - Current skills assessment (from resume)
   - Target role requirements
   - Gap analysis (what's missing)
   - 12-month learning plan to bridge gap

Example:
Target: Staff Engineer at Stripe
Current: Senior Backend Engineer at Amazon
Gaps: Product thinking, 0-1 execution, System design depth
Plan:
- Months 1-3: Take product management course, interview PMs
- Months 4-6: Lead customer-facing technical project
- Months 7-12: Deep dive into Stripe's tech (system design books)
- Result: Job-ready in 12 months

3. Recommended next roles to build skills
4. Side projects to showcase new skills
5. Resources to study
```

**Implementation Prompt:**
```
"Create a skill development roadmap interface with:
1. Current vs Target comparison:
   - Show radar chart or skill matrix
   - Current skills in green, gaps in red
2. Gap analysis table:
   - Skill name | Current level | Target level | Importance
3. Learning roadmap (12 months):
   - Timeline broken into quarters
   - Specific milestones each quarter
   - Resources (courses, projects, experiences)
4. Recommended roles:
   - 'Next move: Senior Engineer with tech lead scope (6 months)'
   - 'Then: Staff Engineer opportunity opens up'
5. Side project suggestions:
   - 'Build X to showcase skill Y'
6. Success metrics:
   - 'Check in at 6 months, assess progress'"
```

### **Feature 4: Salary Negotiation Assistant**
```
Workflow:
1. User pastes job offer details:
   - Base salary
   - Equity (shares + vesting schedule)
   - Sign-on bonus
   - Other benefits

2. System analyzes:
   - Your market value (from profile)
   - Typical offer for this company/role
   - Percentile of this offer (20th? 50th? 80th?)
   - How much room to negotiate
   - Whether you're being lowballed

3. Generates:
   - Negotiation script (specific, not generic)
   - Research showing market comparables
   - Tactics that worked for others at this company
   - What's negotiable vs fixed
   - Expected outcome from negotiation

Example:
"Your offer is at 35th percentile for your level.
Typical range: ₹45-55L base.
YOU CAN NEGOTIATE: Base salary, equity, sign-on
Suggested script: [specific text]
Expected increase: 15-20% ($5-7L)
Historical data: 60% of candidates successfully negotiate at Google"
```

**Implementation Prompt:**
```
"Create a salary negotiation tool with:
1. Offer input form:
   - Base salary field
   - Equity (shares + vesting)
   - Sign-on bonus
   - Other benefits
2. Market analysis:
   - Show your market value (from profile)
   - Show typical range for this role at this company
   - Percentile indicator (you're at 30th percentile)
3. Negotiation strategy:
   - What's negotiable
   - Recommended ask (specific number)
   - Negotiation script (copy-paste ready)
   - Tactics that worked for others
4. Risk assessment:
   - 'Is this a good offer overall?' (Yes/No + explanation)
   - Counter-offer suggestions
5. Equity calculator:
   - 'Based on [stock growth assumptions], equity could be worth ₹X'"
```

### **Feature 5: Career Pivot Assessment**
```
Workflow:
1. User describes situation:
   - Current role (Backend Engineer)
   - Considering switch (Product Manager)
   - Motivation (want customer focus, higher growth ceiling)

2. System analyzes:
   - Is this switch realistic? (Yes/very difficult/no)
   - What skills transfer? (What doesn't transfer?)
   - How long would it take? (6 months / 2 years / risky)
   - What's the path? (Next role to build credibility)
   - Salary impact? (Usually +10% initially, +30% long-term)

Example:
"Backend Engineer → PM is realistic (15% success rate)
Transferable: Technical depth, leadership, system thinking
Missing: Product sense, UX thinking, metrics obsession
Time to be credible PM: 18-24 months
Path: 1) Stay as PM-adjacent role (Tech Lead Product), 
      2) Transition to Associate PM, 
      3) Move to full PM role
Salary: -10% initially (learn), +30% at PM3 level
Best companies for transition: Startups > Spotify > Google"
```

**Implementation Prompt:**
```
"Create a career pivot analyzer with:
1. Input: Current role → Target role (dropdown)
2. Analysis:
   - Feasibility score (1-10)
   - Why this switch works or doesn't
3. Skills mapping:
   - Transferable skills (green)
   - Skills to build (red)
4. Transition timeline:
   - Time to credential (6 months, 2 years, etc.)
   - Intermediate roles recommended
   - Companies that enable transition
5. Financial impact:
   - Salary in current path in 5 years (trajectory)
   - Salary in switched path in 5 years
   - Net impact of the switch
6. Success factors:
   - What matters for this transition
   - Common mistakes people make
7. Community insights:
   - 'X people made this transition'
   - 'Average time: Y months'
   - 'Success rate: Z%'"
```

### **Feature 6: Promotion Readiness Checker**
```
Workflow:
1. User describes situation:
   - Current level (Senior Engineer)
   - Target level (Staff Engineer)
   - Company (Amazon)
   - Time to promotion? (6 months, 1 year, 2 years)

2. System shows:
   - What Staff Engineer role requires (specific to company)
   - Gaps between current performance and target
   - 6-month action plan to get promoted
   - Key metrics to track
   - What to communicate to manager

Example for Amazon:
"To be promoted to L7 (Principal Engineer), you need:
✓ Technical depth: You have this (5 yrs distributed systems)
✓ Leadership: Mentoring 2+ senior engineers (gap: do this now)
✗ Influence across teams: Get on cross-team initiative (gap: urgent)
✗ Ownership of 0-1 project: Propose new platform (gap: propose next week)

Action plan:
Month 1: Volunteer to mentor 2 senior engineers, propose new platform
Month 2-3: Lead platform design, drive alignment across teams
Month 4-6: Execute platform, measure impact (should be ₹5M business value+)

Success metrics:
- Mentoring feedback (all positive)
- Cross-team influence (alignment achieved)
- Business impact ($$$ or customer impact)

Next conversation: Talk to manager about promotion timeline
"
```

---

## 5. Sample Database Content Examples

### **Example: Career Path Data in Vector Store**

```
Path: Backend Engineer → Senior Backend Engineer → Staff Engineer → Principal Engineer

Level 1: Backend Engineer (Junior)
- Years: 0-2
- Base Salary: ₹15-25L
- Key Skills: Languages (Java/Go), APIs, Databases, Testing
- Focus: Write correct code, understand systems, ship features
- Promotion Signal: 2+ shipped features, good code quality, learning fast

Level 2: Senior Backend Engineer
- Years: 3-6
- Base Salary: ₹40-65L
- Key Skills: System design, scalability, mentoring, decision-making
- Focus: Drive projects to completion, mentor juniors, own service
- Promotion Signal: Led 2+ services, mentored junior, drove technical decisions

Level 3: Staff Engineer
- Years: 7-12
- Base Salary: ₹70-100L
- Key Skills: Technical strategy, organizational influence, 0-1 project success
- Focus: Set technical direction, influence across teams, drive 0-1 projects
- Promotion Signal: Led org-wide initiative (caching strategy), influenced competitors, designed new service
- Time to get promoted: 2-3 years from Senior
- Difficulty: ~30% of Senior Engineers get here (requires luck + skill)

Level 4: Principal Engineer
- Years: 12+
- Base Salary: ₹100-150L+
- Key Skills: Company-wide influence, research, technical thought leadership
- Focus: Shape company's technical direction, solve unsolvable problems
- Promotion Signal: Shaped company strategy, published research/talks, led 2+ 0-1 projects successfully
- Time to get promoted: 3-5 years from Staff
- Difficulty: ~10% of Staff Engineers get here (rare role)

Career Advice at Each Level:
- Junior: Learn, build in public, don't switch jobs early
- Senior: Build leadership skills, manage people, drive impact
- Staff: Think organization-wide, influence without authority, 0-1 projects
- Principal: Be the expert everyone asks, shape strategy
```

### **Example: Job Market Data**

```
Role: Senior Backend Engineer at Stripe

Company Profile:
- Founded: 2010, ~14B valuation (2025)
- Growth: 20% YoY
- Culture: Engineering-first, fast iteration, high bar
- Tech Stack: Scala, Ruby, Kubernetes, Postgres

Salary Range: ₹50-85L base + ₹50-100L equity (4-year vest)

Interview Structure:
- Phone Screen: System design (45 min)
- Virtual Onsite 1: Distributed systems deep dive (60 min)
- Virtual Onsite 2: Coding + architecture (90 min)
- Hiring Manager: Role, growth, team (45 min)
- Debrief: Usually 1 week decision

What They Care About:
1. System design thinking (most important, 50%)
2. Distributed systems knowledge (25%)
3. Code quality (15%)
4. Communication (10%)

Common Questions:
- "Design payment processing system handling 10M TPS"
- "How would you scale a distributed cache?"
- "What tradeoffs would you make in X system?"

Success Tips:
- Ask clarifying questions
- Discuss tradeoffs, not just solutions
- Show you've operated at scale
- Use real examples from your experience

Post-Hire Growth:
- Year 1: Own service, mentor junior engineers
- Year 2: Lead 2-3 engineers, drive architecture decision
- Year 3: Staff Engineer conversation (if performing well)

Negotiation Points:
- Equity is negotiable (typically 10-30% increase possible)
- Base is more fixed but can go up 5-10%
- Sign-on bonus negotiable if relocation needed
- Historical success rate: 45% negotiate successfully

Long-term Potential:
- Stripe is best for: Learning system design, getting to Staff Engineer
- Runway to Staff: 2-3 years if you perform well
- Salary at Staff: ₹80-120L base + equity
```

### **Example: Skill Assessment**

```
Skill: Distributed Systems

Definition: Building systems that work across multiple machines, 
handling failure, managing consistency, scale.

Proficiency Levels:
- Beginner: Understand CAP theorem, can explain trade-offs
- Intermediate: Have built distributed cache, messaging system
- Advanced: Designed system handling 1M+ QPS, understand deep tradeoffs
- Expert: Designed multiple 0-1 systems, think about failure modes naturally

Market Value by Level:
- Beginner: Nice to have, doesn't increase salary
- Intermediate: +10-15% in salary (Senior Engineer requirement)
- Advanced: +20-30% in salary (Staff Engineer requirement)
- Expert: Differentiator for Principal roles

How to Build:
- Months 1-3: Study (DDIA book, papers on consensus)
- Months 4-6: Build (design a cache, build Raft consensus)
- Months 7-12: Operate (own distributed service, debug failures)
- Result: Advanced level after 12 months of focused effort

Interview Value:
- Senior Engineer: Must have intermediate+
- Staff Engineer: Must have advanced+
- Company asks about: Consistency models, failure handling, scalability

Career Trajectory:
- Without: Capped at Senior Engineer level
- With: Can go to Staff Engineer and beyond
```

---

## 6. Implementation Prompts for Later Use

### **Prompt 1: Building the Entire App Structure**
```
"I want to build a Career Development Assistant using Streamlit and Gemini.

Core features:
1. Resume upload → Profile generation
2. Job matching → Personalized recommendations
3. Skill gap analysis → Learning path generation
4. Salary negotiation → Offer analysis + negotiation script
5. Career pivot assessment
6. Promotion readiness checker

Project structure:
- app.py: Main Streamlit interface with tabs
- src/resume_analyzer.py: Extract experience, skills from resume
- src/job_matcher.py: Match user to jobs using RAG
- src/skill_analyzer.py: Assess skills, identify gaps
- src/career_engine.py: Generate recommendations, plans, scripts
- src/document_loader.py: Load career database
- src/vector_store.py: ChromaDB for career data

Use Gemini 2.5-flash-lite for all generation tasks.
Use text-embedding-004 for embeddings.
Use ChromaDB for storing:
- User's resume data (persistent)
- Job market database
- Salary intelligence
- Career frameworks
- Skill progression data

Career database includes:
- Job descriptions for 100+ roles at FAANG/startups
- Salary ranges by role/level/company/location
- Career paths (IC vs management, level progression)
- Skill frameworks (what each skill means, market value)
- Negotiation examples (what succeeded, what didn't)

Create this as a fully functional multi-page Streamlit app.
The app should be ready to deploy and get real users.
Focus on making each feature deeply useful, not broad but shallow."
```

### **Prompt 2: Building Career Database Documents**
```
"Create comprehensive career knowledge documents for the following.
These will be stored in ChromaDB for semantic search.

Create these files (each ~1000-2000 words):

1. documents/career_frameworks/engineering_career_paths.txt:
   - Software Engineer IC track: Junior → Senior → Staff → Principal
   - Engineering Manager track: IC → EM → Manager → Director
   - Product Manager track: APM → PM → Senior PM → Director
   - For each level: responsibilities, skills needed, time to promotion, salary ranges
   - Career transitions between tracks (when makes sense, when doesn't)

2. documents/job_market_data/tech_company_profiles.txt:
   - FAANG companies: Culture, growth, learning opportunity, work-life balance
   - Hot startups: Unicorn potential, equity value, learning speed
   - Include: Growth trajectory, typical roles, interview difficulty, salary ranges

3. documents/salary_intelligence/engineering_salary_ranges.txt:
   - By level (Junior, Senior, Staff, Principal)
   - By company (Amazon, Google, Netflix, Stripe, startups)
   - By location (Bangalore, remote, US)
   - Include equity evaluation, sign-on bonuses, negotiation potential

4. documents/skill_assessment/distributed_systems_skills.txt:
   - What it means (CAP theorem, consistency models, distributed transactions)
   - Why it matters (enables higher-paying roles)
   - How to learn (books, projects, practice)
   - Career impact (can/can't reach Staff without it)
   - Interview questions (what they ask about)

5. documents/promotion_readiness/staff_engineer_criteria.txt:
   - What it takes to become Staff Engineer (company-specific)
   - Amazon L7 criteria
   - Google L6 criteria
   - Stripe Staff criteria
   - Action plans for each (what to do in next 6 months)

Format for semantic search:
- Use clear descriptive text (RAG will chunk and embed)
- Include salary numbers and actual criteria
- Include stories/examples of people who did it
- Use structured data where possible"
```

### **Prompt 3: Building Resume Analysis Logic**
```
"Create a resume_analyzer.py module that:

1. extract_from_resume(resume_text: str) -> dict:
   Input: Resume text
   Output: {
      'years_of_experience': 6,
      'companies': ['Amazon', 'Google'],
      'roles': ['Senior Backend Engineer', 'SDE2'],
      'skills': ['Distributed Systems', 'Kafka', 'Java'],
      'leadership_experience': True,
      'side_projects': ['Open source contrib'],
      'education': 'IIT Delhi, CS'
   }

2. assess_career_level(profile: dict) -> str:
   Input: Extracted profile
   Output: 'Senior Engineer' (vs Junior, Staff, etc.)
   Logic: Years of experience + scope of work → level

3. identify_skill_gaps(current_profile: dict, target_role: str) -> dict:
   Input: Current profile, target (e.g., 'Staff Engineer')
   Output: {
      'have': ['Distributed Systems', 'Leadership'],
      'missing': ['Product thinking', '0-1 execution'],
      'months_to_bridge': 18,
      'action_plan': ['Take product course', 'Lead new project', ...]
   }

4. estimate_market_value(profile: dict) -> dict:
   Input: Extracted profile
   Output: {
      'current_level': 'Senior Engineer',
      'salary_range': '₹50-70L',
      'growth_potential_3_years': '₹75-100L',
      'key_factors': ['Strong in system design (+15%)', 
                      'Weak in product (-10%)'],
      'highest_paid_companies': ['Stripe', 'Amazon', 'Google']
   }

Use RAG to retrieve:
- Career progression frameworks (to assess level)
- Skill demand data (to identify gaps)
- Salary benchmarks (to estimate value)"
```

### **Prompt 4: Building Job Matching Logic**
```
"Create a job_matcher.py module that:

1. match_to_jobs(user_profile: dict, preferences: dict) -> list:
   Input: User's skills + experience, preferences (growth, salary, etc.)
   Output: List of 10 ranked job recommendations
   {
      'rank': 1,
      'job_title': 'Senior Backend Engineer',
      'company': 'Stripe',
      'match_score': 92,
      'why_match': 'Your distributed systems expertise perfectly fits',
      'growth_potential': 'High - Stripe is known for learning',
      'salary_potential': '₹70-85L base, ₹80L equity',
      'interview_difficulty': 'Hard (system design heavy)',
      'company_culture': 'Fast-paced, engineering-first'
   }
   
   Scoring formula:
   - Skill match (50%): How well your skills fit job requirements
   - Growth fit (20%): Learning opportunity vs your preferences
   - Salary match (15%): Does salary meet expectations?
   - Culture fit (15%): Does company culture match preferences?

2. analyze_job_match(user_profile: dict, job_title: str, company: str) -> dict:
   Input: User profile, specific job
   Output: Deep analysis
   {
      'match_score': 85,
      'strengths': ['System design', 'Leadership'],
      'gaps': ['Frontend knowledge'],
      'interview_prep': 'Focus on system design, expect edge cases',
      'salary_range': '₹50-70L',
      'growth_path': 'Can reach Staff Engineer in 3 years',
      'compensation_details': {
         'base_typical': '₹55L',
         'equity_typical': '₹60L over 4 years',
         'sign_on': '₹5L',
         'negotiation_potential': '15-20% increase'
      }
   }

Use RAG to retrieve:
- Job descriptions and requirements
- Company salary data
- Success factors for similar candidates
- Career progression from this role"
```

### **Prompt 5: Building Salary Negotiation Intelligence**
```
"Create a salary_negotiator.py module that:

1. analyze_offer(offer: dict, user_profile: dict) -> dict:
   Input: {base, equity, bonus, company, role}, user profile
   Output: {
      'market_value': '₹50-70L',
      'your_offer_percentile': 35,
      'negotiation_potential': '15-20%',
      'total_comp_4_years': '₹2.8Cr',
      'is_good_offer': 'Below market, but negotiable',
      'recommended_counter': '₹45L base, ₹80L equity'
   }

2. generate_negotiation_script(offer: dict, user_profile: dict) -> str:
   Input: Offer details, user info
   Output: Exact text to use in negotiation call
   
   Example:
   "I appreciate the offer. Based on market data and similar 
   roles at [company], [role] typically offers [range]. Given my 
   experience with [specific wins], and considering I have an 
   offer from [other company] at [amount], I'd like to discuss 
   increasing the offer to [counter-offer]. What's your flexibility?"

3. equity_calculator(shares: int, strike_price: float, 
                     current_price: float, vesting_years: int) -> dict:
   Input: Stock grant details
   Output: {
      'current_value': '₹60L',
      'vesting_schedule': '25% cliff at 1yr, then monthly',
      'likely_value_at_vest': '₹100L (assumes 5% annual growth)',
      'per_month_value': '₹1.25L after cliff',
      'negotiation_leverage': 'Equity is typically +20-30% negotiable'
   }

4. compare_offers(offers: list) -> dict:
   Input: Multiple offers
   Output: Ranking by total comp, growth potential, learning, etc.
   {
      'best_for_money': 'Offer 2 (₹3Cr total)',
      'best_for_growth': 'Offer 1 (Stripe - learning)',
      'best_for_safety': 'Offer 3 (Big company stability)'
   }

Use RAG to retrieve:
- Typical salary ranges for this role/company
- Negotiation success rates
- Historical negotiation examples
- Equity valuation benchmarks
- Cost of living adjustments"
```

---

## 7. Deployment & Marketing Strategy

### **Deployment Checklist**
```
☐ Push to GitHub (public repo)
☐ Deploy on Streamlit Cloud
☐ Create waitlist (email signup)
☐ Setup analytics (Mixpanel)
☐ Create Twitter/LinkedIn accounts
☐ Setup feedback form
☐ Test all 6 features
```

### **Marketing to Viral Adoption**

**Week 1: Launch**
- Post on Blind.com (verified employees, high income bracket)
- Post on r/cscareerquestions (job seekers)
- Post on r/india (Indian audience, relevant)
- Share in engineering Telegram/WhatsApp groups

**Week 2-4: Storytelling**
- Tweet: "I was offered ₹45L. This app told me to ask for ₹60L. They said yes."
- Medium post: "How to read your market value as an engineer"
- LinkedIn: Career development tips using the app

**Month 2: Virality Loop**
- Collect user wins ("Got hired at Stripe because of this")
- Create "Success Stories" page
- Email newsletter: Career tips + people's wins

**Metrics to Track**
- Resumes uploaded (daily)
- Job matches viewed
- Negotiations completed
- Offers negotiated (total increase $)
- User satisfaction

---

## 8. Success Metrics

- **Month 1**: 500 resumes uploaded
- **Month 2**: 2,000 users, 70% return rate
- **Month 3**: 5,000 users, people reporting successful negotiations
- **Viral trigger**: 1 person saves ₹10L+ through negotiation advice (gets shared)

---

**This is comprehensive enough to hand to any AI and get a fully functional app built. Each prompt is self-contained and can be executed independently.**
