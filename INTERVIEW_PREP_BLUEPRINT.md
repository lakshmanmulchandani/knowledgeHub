# Interview Prep Assistant - Project Blueprint

## 1. Project Overview

**Name:** InterviewAI Prep (or InterviewBoost)

**Core Value Proposition:**
Free AI-powered interview preparation assistant that helps candidates practice for real roles by analyzing their specific job description and generating personalized interview prep plans, mock questions, and real-time feedback.

**Target Users:**
- College students interviewing for first job
- Career switchers preparing for technical interviews
- Professionals interviewing at FAANG/startup companies
- International candidates preparing for US/EU tech roles

**Why This Works:**
- **Viral potential**: "Used this to prepare, got hired at Amazon" (highly shareable)
- **High engagement**: Interview prep is iterative (mock → feedback → retry)
- **Free tier sustainable**: Uses free Gemini API, no infrastructure costs
- **Real pain point**: 70% of candidates fail technical interviews due to poor preparation

---

## 2. Data Architecture

### **2.1 Data Sources Structure**

```
documents/
├── coding_questions/
│   ├── easy_problems.txt              (50 problems with explanations)
│   ├── medium_problems.txt             (50 problems)
│   ├── hard_problems.txt               (30 problems)
│   ├── system_design_questions.txt     (15 designs)
│   └── database_design_questions.txt   (10 designs)
├── behavioral_questions/
│   ├── star_method_guide.txt           (Framework + examples)
│   ├── amazon_leadership.txt           (14 principles + Q&As)
│   ├── common_behavioral.txt           (50 standard questions)
│   └── role_specific_behavioral.txt    (Backend/Frontend/PM specific)
├── company_profiles/
│   ├── google_engineering.txt          (Tech stack, culture, interview style)
│   ├── amazon_engineering.txt          (Same)
│   ├── netflix_engineering.txt
│   ├── microsoft_engineering.txt
│   ├── meta_engineering.txt
│   ├── apple_engineering.txt
│   └── startup_typical.txt             (Generic startup culture)
├── interview_patterns/
│   ├── backend_engineer_prep.txt       (Common patterns, skills needed)
│   ├── frontend_engineer_prep.txt
│   ├── full_stack_engineer_prep.txt
│   ├── data_engineer_prep.txt
│   ├── devops_engineer_prep.txt
│   ├── product_manager_prep.txt
│   └── qa_engineer_prep.txt
└── preparation_guides/
    ├── first_round_tips.txt            (Phone screen, online assessment)
    ├── technical_round_tips.txt        (DSA, system design, coding)
    └── onsite_round_tips.txt           (Loop interviews, strategies)
```

### **2.2 Data Collection (Free Sources)**

**Coding Problems:**
- LeetCode top problems (public discussions section)
- HackerRank problem statements
- GeeksforGeeks interview questions
- GitHub: awesome-interview-questions repositories

**Behavioral Questions:**
- Amazon's public Leadership Principles page
- Google's interview prep guides
- Reddit: r/cscareerquestions (real interview experiences)
- Glassdoor reviews (company-specific patterns)

**Company Profiles:**
- Company careers page (mission, values, tech stack)
- Glassdoor company reviews
- LinkedIn company pages
- Recent tech blogs/engineering posts

**How to Format:**
```
Question: What is a binary search tree?
Answer: A BST is a node-based data structure where...
Explanation: Why this matters for interviews...
Time Complexity: O(log n) average, O(n) worst case
Space Complexity: O(h) where h is height
Similar Problems: Validate BST, Insert into BST, Delete from BST
Companies Asked By: Google, Amazon, Microsoft, Facebook
Difficulty: Medium
```

---

## 3. Architecture & RAG Workflow

### **3.1 System Components**

```
User Input (Job Description/Question)
           ↓
    [Document Loader]
    - Chunks job description
    - Chunks are embedded using text-embedding-004
           ↓
    [Vector Store - ChromaDB]
    - Stores JD chunks + coding questions + behavioral Q&As
    - Stores company profiles + interview patterns
           ↓
    [Semantic Search + Retrieval]
    - User asks "What should I prepare?" 
    - System retrieves relevant JD sections, similar interview patterns
           ↓
    [Prompt Engineering - Gemini 2.5-flash-lite]
    - Context: Retrieved company profile + interview patterns + user's JD
    - Generates personalized prep plan / mock questions / feedback
           ↓
    User Receives Personalized Response
```

### **3.2 Three Core RAG Workflows**

**Workflow 1: Personalized Prep Plan**
```
Input: User uploads job description for "Senior Backend Engineer at Netflix"

RAG Retrieval:
- Retrieve relevant JD sections (distributed systems, Java, Kafka)
- Retrieve backend engineer interview patterns from vector store
- Retrieve Netflix company profile + tech stack info

Prompt to Gemini:
"Based on this job description: [JD chunks]
And typical backend engineer interview patterns: [patterns]
And this company's culture: [company info]

Create a 4-week interview prep plan with:
1. Week 1: Key topics to master
2. Week 2: Practice problems (with difficulty progression)
3. Week 3: Mock interviews (specific to this company)
4. Week 4: Final review + confidence building

Format as actionable daily tasks."

Output: Personalized 4-week prep timeline
```

**Workflow 2: Mock Interview Questions**
```
Input: User selects "Mock Technical Interview" for their role

RAG Retrieval:
- Retrieve coding problems matching their role/company difficulty
- Retrieve any company-specific patterns (Netflix loves system design)
- Retrieve similar interview questions from vector store

Prompt to Gemini:
"Generate 3 mock interview questions for a Backend Engineer at Netflix:
- Based on these common patterns: [patterns]
- Focusing on these skills from their JD: [skills extracted]
- Difficulty: Medium to Hard

For each question, provide:
1. Problem statement
2. What the interviewer is looking for
3. Approach hints (without full solution)
4. Follow-up questions they might ask
5. Time limit (usually 45 mins for coding)"

Output: 3 realistic mock questions with evaluation criteria
```

**Workflow 3: Feedback on User's Answer**
```
Input: User submits their answer to a mock question

RAG Retrieval:
- Retrieve similar solved problems from vector store
- Retrieve evaluation criteria and common mistakes
- Retrieve tips for this specific company

Prompt to Gemini:
"User answered this question: [user's answer]
Expected solution approach: [from vector store]
Interview level: Backend Engineer at Netflix

Provide:
1. Correctness score (0-100)
2. What they did well
3. 2-3 improvements needed
4. How a Google engineer would solve it (comparison)
5. Follow-up questions to practice next

Be encouraging but honest."

Output: Detailed feedback with improvement areas
```

---

## 4. Feature Breakdown

### **Feature 1: JD Upload & Analysis**
```
User Journey:
1. Click "Start Interview Prep"
2. Paste job description (or upload PDF)
3. System automatically extracts:
   - Required skills
   - Years of experience
   - Tech stack mentioned
   - Company (if available)
   - Role level (junior/senior/manager)

4. Shows: "We found your interview includes these topics:
   - Distributed Systems
   - Java/Spring Boot
   - Apache Kafka
   - System Design
   - Database Optimization"
```

**Implementation Prompt:**
```
"Create a Streamlit form that:
1. Has a text area for job description (min 200 chars)
2. Has a file uploader for PDF JDs
3. Uses Gemini to extract: required_skills, tech_stack, years_exp, role_level
4. Stores this in session state
5. Shows extracted info in an expandable section
6. Button: 'Continue to Prep Plan'"
```

### **Feature 2: Personalized Prep Plan**
```
Workflow:
1. System generates a 4-week plan
2. Shows week-by-week breakdown:
   - Week 1: Data Structures & Algorithms review
   - Week 2: Company-specific topics (Kafka for Netflix)
   - Week 3: Full system design projects
   - Week 4: Mock interviews + final prep

3. Each week shows daily tasks
4. User can click each task for more details
```

**Implementation Prompt:**
```
"Create a Streamlit page that:
1. Displays a 4-week interview prep plan (markdown format)
2. Uses columns to show Week 1 | Week 2 | Week 3 | Week 4
3. Each week is expandable with daily tasks
4. Sidebar shows: Role Level, Company, Estimated prep time (40 hrs/week)
5. Button: 'Start Mock Interview' at the bottom
6. Save plan button (stores to session)"
```

### **Feature 3: Mock Interview Mode**
```
Workflow:
1. User selects interview type:
   - Technical Coding (45 mins)
   - System Design (60 mins)
   - Behavioral (30 mins)
   - Full Loop (3 hours)

2. System generates questions based on user's JD
3. Timer counts down
4. User types solution in code editor (syntax highlighting)
5. Submit button sends for evaluation

Evaluation:
- Shows correctness, approach quality, code quality
- Compares to expected solution from vector store
- Gives feedback and follow-up questions
```

**Implementation Prompt:**
```
"Create a mock interview interface with:
1. Radio buttons: 'Coding (45min)' | 'System Design (60min)' | 'Behavioral (30min)'
2. Problem statement in a large card
3. Expandable 'Hints' section (hint 1, hint 2, hint 3)
4. Code editor with Python/Java/JS syntax highlighting
5. Timer countdown (red when < 10 mins)
6. Submit button that sends to Gemini for evaluation
7. Results show: Correctness, Strengths, Weaknesses, Next Steps"
```

### **Feature 4: Company-Specific Prep**
```
Workflow:
1. User selects company from dropdown (Google, Amazon, Netflix, etc.)
2. System shows:
   - Company culture overview
   - Typical interview structure
   - Common questions asked
   - Success tips from previous interviews
   - Glassdoor insights (aggregated patterns)

3. User can filter practice questions by company
```

**Implementation Prompt:**
```
"Create a company profile page with:
1. Dropdown select for major tech companies
2. Display company info: founded, HQ, tech stack
3. Show interview structure (phone → online → onsite)
4. List 5 most common questions for this company
5. Show culture insights (from Glassdoor data in vector store)
6. Button: 'Practice Company-Specific Questions'
7. Display difficulty distribution for this company"
```

### **Feature 5: Progress Tracking**
```
Show user their journey:
- Mock interviews completed
- Problem categories mastered (70% in Arrays, 40% in Graphs)
- Company-specific prep status
- Confidence score (user-rated)
- Time spent on prep
- Estimated readiness score
```

**Implementation Prompt:**
```
"Create a progress dashboard with:
1. Cards showing:
   - Total mock interviews: 5/10
   - Topics mastered: Arrays (90%), Strings (75%), Graphs (40%)
   - Companies practiced: Google, Amazon, Netflix
   - Hours spent: 12/40 recommended
2. Pie chart: Problem type distribution
3. Line chart: Confidence score over time
4. Button: 'Print progress report' (for motivation)"
```

---

## 5. Sample Database Content Examples

### **Example: Coding Question in Vector Store**

```
Topic: Binary Search Tree - Validate BST
Difficulty: Medium
Companies: Google, Amazon, Microsoft, Meta
Role: Backend Engineer, Full Stack Engineer

Problem:
Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys less than the node's key.
- The right subtree of a node contains only nodes with keys greater than the node's key.
- Both the left and right subtrees must also be binary search trees.

Example:
Input: root = [2,1,3]
Output: true

Constraints:
- Tree nodes count: [1, 10^4]
- Node.val: [-2^31, 2^31 - 1]

Approach:
1. In-order traversal (iterative) - O(n) time, O(h) space
2. Recursive with min/max bounds - O(n) time, O(h) space
3. Valid range approach - O(n) time, O(1) space

Solution (Python):
```python
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(node, min_val, max_val):
            if not node:
                return True
            if node.val <= min_val or node.val >= max_val:
                return False
            return (validate(node.left, min_val, node.val) and 
                    validate(node.right, node.val, max_val))
        return validate(root, float('-inf'), float('inf'))
```

Time Complexity: O(n)
Space Complexity: O(h) where h is height
Similar Problems: Insert into BST, Delete from BST, Trim BST
Follow-up Questions: 
- What if values can be duplicates?
- How would you solve this iteratively?
- Can you do this in one pass?
```

### **Example: Behavioral Question in Vector Store**

```
Question: "Tell me about a time you had to deal with a difficult team member."
Category: Teamwork, Conflict Resolution
Companies: Amazon, Google, Microsoft

STAR Framework Answer:

Situation: 
"In my previous project at Flipkart, we had a senior developer who was resistant to code reviews. 
He would submit large PRs (1000+ lines) and got defensive about feedback."

Task: 
"As the tech lead, I needed to improve code quality and team collaboration without creating 
conflict with an experienced team member."

Action:
"I scheduled a 1-on-1 conversation (not in public) to understand his perspective. 
He felt his expertise was being questioned. I then:
1. Acknowledged his expertise publicly
2. Framed code reviews as quality gates, not criticism
3. Suggested breaking PRs into smaller chunks (for review velocity)
4. Offered to review his code first before team reviews
5. Created coding standards doc with his input"

Result:
"Within 2 weeks, PR review time dropped from 3 days to 1 day. Team morale improved. 
He became our second-strongest code reviewer. This taught me that resistance often comes 
from how you approach someone, not the change itself."

Interview Insights:
- Shows: Leadership, empathy, communication, problem-solving
- What interviewer looks for: How you handle difficult interpersonal situations
- Red flags they're listening for: Blaming others, not taking responsibility
- Green flags: Empathy, action-oriented, measurable outcomes

Follow-up Questions They Might Ask:
1. "What would you do if he refused to change?"
2. "How did you measure success?"
3. "Tell me about another conflict you resolved"
```

### **Example: Company Profile in Vector Store**

```
Company: Netflix Engineering Culture

Overview:
"Netflix operates on a culture of freedom and responsibility. 
They famously have minimal bureaucracy and expect engineers to be autonomous."

Tech Stack:
- Backend: Java, Kotlin, Python
- Frontend: React, Node.js
- Data: Spark, Kafka, Cassandra
- DevOps: AWS, Docker, Kubernetes

Interview Structure:
1. Phone Screen (45 min): Technical depth check + culture fit
2. Online Assessment: Coding problem (1.5 hours)
3. Onsite Loop:
   - System Design (60 min): Design a streaming service, caching strategy
   - Coding (45 min): Medium to hard problem
   - Architecture Discussion (45 min): How Netflix serves 250M users
   - Behavioral (30 min): Autonomy, decision-making, conflict resolution

What They Value:
- Bias to action (don't wait for perfect info)
- Simplicity (avoid overengineering)
- Autonomous decision-making
- Customer obsession
- Dealing with chaos (scale, latency, reliability)

Common Interview Topics:
- Distributed systems (streaming at scale)
- Caching strategies (Redis, Memcached)
- Message queues (Kafka, RabbitMQ)
- Microservices architecture
- Observability and monitoring

Example System Design Questions:
1. "Design Netflix's recommendation system"
2. "Design a video streaming service with adaptive bitrate"
3. "How would you handle a data center failure?"

Culture Insights:
"Netflix moves fast. They expect you to make decisions with incomplete information. 
Not a place for people who need explicit instructions. Very high performer culture."
```

---

## 6. Implementation Prompts for Later Use

### **Prompt 1: Building the Entire App Structure**
```
"I want to build an Interview Prep Assistant using Streamlit and Gemini.

Project structure:
- app.py: Main Streamlit interface with tabs for each feature
- src/qa_chain.py: LangChain RAG logic for generating prep plans
- src/interview_engine.py: Logic for generating mock questions + feedback
- src/document_loader.py: Load interview database documents
- src/vector_store.py: ChromaDB vector store

Features:
1. Upload job description and analyze it
2. Generate 4-week personalized prep plan
3. Mock interview with timer and code editor
4. Company-specific interview prep
5. Progress tracking dashboard

Use Gemini 2.5-flash-lite for all generation tasks.
Use text-embedding-004 for embeddings.
Use ChromaDB for vector storage.

Sample interview database is in documents/ folder with:
- coding_questions/ (easy, medium, hard problems with solutions)
- behavioral_questions/ (STAR method Q&As)
- company_profiles/ (Google, Amazon, Netflix, Microsoft, Meta, etc.)
- interview_patterns/ (role-specific prep guides)

Create this as a fully functional multi-page Streamlit app.
Each page should have proper session state management.
The app should be ready to share publicly."
```

### **Prompt 2: Building Interview Database Documents**
```
"Create comprehensive interview preparation documents for the following topics.
These will be stored in ChromaDB for semantic search.

Create these files (each ~1000-2000 words):

1. documents/coding_questions/medium_problems.txt:
   - 30 medium-level LeetCode-style problems
   - Include: Problem statement, constraints, examples, solution (Python), time/space complexity
   - Cover: Arrays, Strings, Linked Lists, Binary Trees, Graphs, Dynamic Programming
   - Format: Use clear sections with ### headers

2. documents/behavioral_questions/amazon_leadership.txt:
   - All 14 Amazon Leadership Principles
   - 3-4 sample questions per principle
   - STAR method answer examples
   - What interviewers listen for

3. documents/company_profiles/google_engineering.txt:
   - Company culture, interview style, tech stack
   - Interview loop structure
   - Common questions asked in Google interviews
   - Tips for passing

4. documents/interview_patterns/backend_engineer_prep.txt:
   - Skills needed (Distributed Systems, Databases, etc.)
   - Topic progression (week by week)
   - Most important areas to focus on
   - Resources and practice problems by topic

Create these in a format optimized for semantic search:
- Use clear, descriptive text (RAG will chunk and embed this)
- Include context and explanations (not just problem statements)
- Use ### headers for sections
- Include examples with full code snippets"
```

### **Prompt 3: Building the Prep Plan Generation Logic**
```
"Create an interview_engine.py module that:

1. analyze_jd(job_description: str) -> dict:
   Input: Raw job description text
   Output: {
      'required_skills': ['Distributed Systems', 'Java', 'Kafka'],
      'experience_years': 5,
      'role_level': 'senior',
      'company': 'Netflix',
      'role_title': 'Backend Engineer',
      'key_topics': ['system design', 'distributed systems', 'microservices']
   }

2. generate_prep_plan(analysis: dict, days_available: int = 28) -> str:
   Input: JD analysis, number of days to prepare
   Output: Markdown formatted 4-week prep plan with:
   - Week 1-4 overview
   - Daily tasks (3-4 tasks per day)
   - Time allocation
   - Mock interview schedule
   - Company-specific prep days
   
   Use RAG:
   - Retrieve interview patterns for this role
   - Retrieve company profile
   - Use Gemini to generate personalized plan

3. generate_mock_questions(role: str, company: str, question_type: str) -> list:
   Input: role (Backend Engineer), company (Google), type (coding/system_design/behavioral)
   Output: List of 3 mock questions with:
   - Problem statement
   - What interviewer looks for
   - Approach hints
   - Follow-up questions
   - Time limit
   
   Use RAG to retrieve similar questions and company patterns

4. evaluate_answer(question: str, user_answer: str, expected_approach: str) -> dict:
   Input: Question, user's answer, expected solution approach
   Output: {
      'correctness_score': 75,
      'strengths': ['Good time complexity', 'Clean code structure'],
      'weaknesses': ['Missed edge case', 'Could use HashMap'],
      'feedback': 'Overall solid approach...',
      'next_steps': ['Practice similar problems', '...'],
      'follow_up_questions': ['What if...', '...']
   }
   
   Use Gemini to evaluate fairly and encouragingly"
```

### **Prompt 4: Building the Streamlit UI**
```
"Create a Streamlit app (app.py) with the following structure:

Navigation:
- Sidebar with tabs: Home | Prep Plan | Mock Interview | Company Prep | Progress

1. HOME Tab:
   - Hero section: 'Get AI-Powered Interview Coaching'
   - Input: Paste job description or upload PDF
   - Button: 'Analyze Job Description'
   - Shows extracted info (skills, company, role level)

2. PREP PLAN Tab:
   - Displays 4-week personalized plan
   - Columns for Week 1 | Week 2 | Week 3 | Week 4
   - Each week expandable with daily tasks
   - Sidebar shows: Prep mode (40 hrs/week recommended)
   - Download plan as PDF button
   - Button: 'Start Mock Interview'

3. MOCK INTERVIEW Tab:
   - Radio select: 'Coding (45min)' | 'System Design (60min)' | 'Behavioral (30min)'
   - Problem statement displayed
   - Expandable 'Hints' section
   - Code editor with syntax highlighting (Python/Java/JS)
   - Timer countdown (changes color at 10 min remaining)
   - Submit button
   - Results show: Score, Feedback, Next Steps

4. COMPANY PREP Tab:
   - Dropdown: Select company (Google, Amazon, Netflix, Microsoft, Meta, etc.)
   - Company overview card
   - Interview structure timeline
   - 5 most common questions
   - Culture insights
   - Filter practice problems by company

5. PROGRESS Tab:
   - Cards: Interviews completed, Topics mastered, Companies practiced
   - Progress bars for each major topic
   - Charts: Problem difficulty distribution, Confidence over time
   - Print progress report button

Requirements:
- Use st.session_state for persistent data across tabs
- Implement lazy loading for QA chain
- Show loading spinners during RAG retrieval
- Error handling for API failures
- Footer with deployment URL and social links"
```

### **Prompt 5: Deploying to Production**
```
"Help me deploy this Interview Prep Assistant to production so real users can access it.

Requirements:
- Free tier (no payment)
- Auto-restart if crashes
- Can handle 100+ concurrent users
- HTTPS enabled
- Email notifications for feedback

Deployment options to evaluate:
1. Streamlit Cloud (recommended - free, auto-deploys from GitHub)
2. Railway.app (free tier, good for hobby projects)
3. Hugging Face Spaces (free, works with Streamlit)
4. Render (free tier with limitations)

Choose the best option and:
1. Setup GitHub repository
2. Create deployment config files
3. Setup environment variables securely
4. Configure custom domain (optional)
5. Setup monitoring/logging
6. Create deployment checklist

Also create a marketing plan:
- Post on r/cscareerquestions (Reddit)
- Post on ProductHunt
- Create Twitter thread with before/after results
- LinkedIn posts (hiring community)
- Share with college coding groups"
```

---

## 7. Deployment & Marketing Strategy

### **Deployment Checklist**
```
☐ Push to GitHub (public repo)
☐ Deploy on Streamlit Cloud (free)
☐ Set up custom domain (optional)
☐ Configure analytics (Mixpanel or Plausible)
☐ Setup error tracking (Sentry)
☐ Create public URL
☐ Test all features
☐ Setup feedback form (Typeform)
```

### **Marketing to Get Real Users**

**Week 1-2: Product Launch**
- Post on r/cscareerquestions: "I built a free AI interview prep tool, here's how to use it"
- Post on ProductHunt with tagline: "Free AI Interview Coach - Prep with real company patterns"
- Create demo video (GIF/YouTube) showing upload JD → get prep plan
- Share with coding communities (Discord, Slack groups)

**Week 3-4: Virality**
- Collect user testimonials: "Used this, got hired at [Company]"
- Create Twitter thread: "How I prepared for Google interviews (using AI)"
- Write Medium post: "Why interview prep with AI is different"
- Share in college coding WhatsApp groups

**Months 2-3: Community**
- Create Discord server for users to share experiences
- Weekly "Mock Interview" challenges
- Leaderboards (most problems solved)
- Weekly email newsletter with interview tips

**Metrics to Track**
- Users uploaded (daily)
- Mock interviews completed
- Conversion rate (JD uploaded → completed prep plan)
- User feedback score (1-5 rating)
- Job offers received (ask users)

---

## 8. Advanced Features (Phase 2)

Once you have traction:

1. **Video Interviews**: Record yourself answering, get AI feedback on tone/confidence
2. **Live Mock Interviews**: Schedule with community members
3. **Resume Analyzer**: "Does your resume match this JD?"
4. **Salary Negotiation Coach**: AI helps negotiate job offers
5. **Interview Insights**: Analytics dashboard (how many pass Google vs Amazon?)
6. **Gamification**: Badges, streaks, achievements
7. **Community Features**: Forums, study groups, mentorship
8. **Premium Features**: Priority queue, 1-on-1 feedback, LinkedIn optimization

---

## 9. Key Success Metrics

- **User acquisition**: 100 users in first month
- **Engagement**: 80% return rate (users come back multiple times)
- **Conversion**: 60% of users complete at least 1 full prep cycle
- **Outcome**: Track how many get job offers
- **Virality**: 40% of new users via word-of-mouth

---

## Implementation Timeline

**Phase 1 (Week 1-2): MVP**
- Build Streamlit UI (all 5 tabs)
- Create interview database (500 problems + 100 behavioral Q&As + 5 company profiles)
- Implement RAG for prep plan generation
- Deploy to Streamlit Cloud

**Phase 2 (Week 3-4): Polish & Scale**
- Add code editor with syntax highlighting
- Implement timer and scoring system
- Create progress tracking
- Setup analytics

**Phase 3 (Month 2): Growth**
- Marketing blitz (Reddit, ProductHunt, Twitter)
- Collect user feedback
- Fix bugs based on real user usage
- Plan Phase 2 features

---

## How to Use This Document

When you're ready to build:
1. Pick "Prompt 1" and give to AI with your project directory
2. Follow up with "Prompt 2" to generate interview database
3. Use "Prompt 3" to build the engine logic
4. Use "Prompt 4" to create the Streamlit interface
5. Use "Prompt 5" when ready to deploy

Each prompt is self-contained and can be run independently with context from this document.

---

**End of Blueprint**
