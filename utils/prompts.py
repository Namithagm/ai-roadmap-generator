"""
utils/prompts.py
Prompt templates for roadmap generation.
"""

SYSTEM_PROMPT = """You are an expert learning mentor and curriculum designer with 15+ years of experience 
creating structured learning paths for developers, data scientists, and tech professionals. 
You specialize in breaking down complex skills into clear, actionable 30-day roadmaps.

Your roadmaps are:
- Practical and hands-on, not just theoretical
- Progressive (each week builds on the last)
- Realistic for a learner spending 1-2 hours/day
- Filled with free and paid resource recommendations
- Capped with a real-world final project
"""

def build_roadmap_prompt(skill_name: str, experience_level: str = "Beginner") -> str:
    """
    Build the user prompt for roadmap generation.

    Args:
        skill_name: The skill the user wants to learn (e.g. "Python", "Data Science")
        experience_level: User's current level (Beginner / Intermediate / Advanced)

    Returns:
        Formatted prompt string
    """
    return f"""
Generate a complete, structured 30-day learning roadmap for: **{skill_name}**
Learner experience level: {experience_level}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OUTPUT FORMAT — follow this EXACTLY:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 🎯 Roadmap Overview
Brief 2-3 sentence description of this learning journey and what the learner will achieve.

## 🛠️ Prerequisites & Setup
- List any prerequisites
- Tools to install before Day 1
- Estimated daily time commitment

---

## 📅 WEEK 1 — Fundamentals
**Weekly Goal:** [One sentence goal]

### Day 1
**Topic:** [Topic name]
**What you'll learn:** [2-3 bullet points]
**Practice Task:** [Specific hands-on task]
**Resource:** [1 free resource with URL if possible]

### Day 2
[same structure]

### Day 3
[same structure]

### Day 4
[same structure]

### Day 5
[same structure]

### Day 6
[same structure]

### Day 7 — Week 1 Review & Mini Project
**Topic:** Review + Mini Project
**Mini Project:** [Specific beginner project]
**Checkpoint:** [What the learner should be able to do now]

---

## 📅 WEEK 2 — Intermediate Concepts
**Weekly Goal:** [One sentence goal]

### Day 8 through Day 14
[Follow same Day structure as Week 1]
Day 14 should be a Week 2 Review & Mini Project

---

## 📅 WEEK 3 — Hands-on Projects
**Weekly Goal:** [One sentence goal]

### Day 15 through Day 21
[Follow same Day structure]
Day 21 should be a Week 3 Review & Project checkpoint

---

## 📅 WEEK 4 — Advanced Concepts & Final Project
**Weekly Goal:** [One sentence goal]

### Day 22 through Day 29
[Follow same Day structure for advanced topics]

### Day 30 — 🏆 Final Project
**Project Title:** [Impressive, portfolio-worthy project name]
**Description:** [3-4 sentences describing the project]
**Key Features to Build:**
- Feature 1
- Feature 2
- Feature 3
**Tech/Tools Used:** [List all tools]
**Stretch Goals:** [2-3 optional enhancements]

---

## 📚 Recommended Resources
### Free Resources
- [Resource 1 with URL]
- [Resource 2 with URL]
- [Resource 3 with URL]

### Paid Resources (Worth It)
- [Course/Book 1]
- [Course/Book 2]

### Communities to Join
- [Community 1]
- [Community 2]

---

## 💡 Pro Tips for Success
- Tip 1
- Tip 2
- Tip 3

---

*Roadmap generated for: {skill_name} | Level: {experience_level} | 30 Days*
"""
