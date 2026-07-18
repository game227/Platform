# DTM ONLINE ACADEMY

# EXAM SYSTEM REQUIREMENTS DOCUMENT

Version: 1.0

System Type:

Smart Examination & Assessment System


---

# 1. PURPOSE


Exam System is designed to measure student knowledge after lessons and courses.


The system must:


- Check understanding
- Evaluate progress
- Unlock next lessons
- Generate statistics
- Identify weak topics
- Motivate students


---

# 2. EXAM STRUCTURE


Exam hierarchy:


Subject

↓

Course

↓

Module

↓

Lesson

↓

Exam

↓

Question

↓

Answer



---

# 3. EXAM TYPES


System supports multiple exam types.


## 3.1 LESSON TEST


Purpose:


Check knowledge after one lesson.


Example:


Lesson:

Quadratic Equation


Test:

10 questions



---

## 3.2 MODULE EXAM


Purpose:


Check several lessons together.


Example:


Algebra Module Exam


---

## 3.3 COURSE FINAL EXAM


Purpose:


Final course evaluation.


Example:


Complete Mathematics Course Test



---

## 3.4 PRACTICE EXAM


Purpose:


Extra preparation.


Features:


Unlimited attempts


No progress restriction



---

# 4. EXAM MODEL


Exam fields:


title


description


type


course


module


lesson


duration


question_count


passing_score


attempt_limit


random_questions


random_answers


show_result


is_active


created_by


created_at


updated_at



---

# 5. PASSING SCORE SYSTEM


IMPORTANT:


Passing score must NOT be hardcoded.


It is controlled from database.


Priority:


Lesson Setting


↓

Course Setting


↓

Global Platform Setting



Example:


Global:

80%



Course:

85%



Lesson:

90%



Final:


Lesson value is used.



---

# 6. QUESTION SYSTEM


Question fields:


exam


question_text


image


explanation


difficulty


points


order_number


created_at



---

# 7. QUESTION TYPES


System should support:


## Multiple Choice


One correct answer.



Example:


2+2=?


A)3

B)4

C)5



Correct:

B



---

## Multiple Correct Answers


Several answers can be correct.



---

## True / False


Example:


Python is programming language.


True



---

## Image Question


Question contains image.



Future support:


Audio question


Video question



---

# 8. ANSWER SYSTEM


Answer fields:


question


answer_text


image


is_correct


order_number



---

# 9. QUESTION BANK


Create reusable question database.


Teacher can:


Create questions


Search questions


Filter questions


Reuse questions



Filters:


Subject


Topic


Difficulty


Year



---

# 10. RANDOM QUESTION SYSTEM


Optional feature.


When enabled:


System randomly selects questions.



Example:


Question bank:


100 questions



Exam:


20 random questions



---

# 11. RANDOM ANSWER SYSTEM


Answer options can be shuffled.


Purpose:


Prevent copying.



---

# 12. EXAM TIMER


Exam can have time limit.


Example:


20 minutes



Features:


Countdown


Auto submit


Warning messages



---

# 13. EXAM ATTEMPTS


Controlled by settings.


Example:


Maximum attempts:

3



After limit:


Exam locked.



---

# 14. STUDENT EXAM FLOW


Process:


Open Exam


↓

Show instructions


↓

Start timer


↓

Answer questions


↓

Submit


↓

Calculate result


↓

Show statistics


↓

Update progress



---

# 15. AUTO EVALUATION SYSTEM


System automatically calculates:


Correct answers


Wrong answers


Percentage


Score


Pass/fail status



---

# 16. SCORE CALCULATION


Example:


Questions:

10


Correct answers:

8


Result:


80%



Formula:


(correct answers / total questions) × 100



---

# 17. RESULT SYSTEM


Exam result stores:


student


exam


score


percentage


passed


time_spent


attempt_number


created_at



---

# 18. STUDENT RESULT PAGE


Display:


Final score


Percentage


Status


Correct answers


Wrong answers


Time


XP reward


Weak topics



---

# 19. ANSWER REVIEW


Settings controlled.


Options:


Show immediately


Show after completion


Hide answers



---

# 20. LESSON UNLOCK SYSTEM


Exam result affects learning path.


Example:


Passed:


80%+


↓

Next lesson unlocked



Failed:


Retry allowed



---

# 21. WEAK TOPIC ANALYSIS


System tracks:


Wrong answers


Frequently missed topics


Difficulty areas



Example:


Student weakness:


Algebra equations



Recommendation:


Repeat Algebra lessons.



---

# 22. EXAM ANALYTICS


Teacher sees:


Average score


Pass rate


Most difficult questions


Common mistakes



---

# 23. ADMIN ANALYTICS


Admin sees:


Total exams


Student performance


Success rate


Subject statistics



---

# 24. LEADERBOARD INTEGRATION


Exam results can generate:


XP


Ranking points


Achievements



Example:


Perfect exam:


+100 XP



---

# 25. ANTI-CHEATING FEATURES


Future support:


Question randomization


Answer randomization


Time limits


Attempt limits


Activity monitoring



---

# 26. EXAM SECURITY


Protect:


Question database


Correct answers


Exam access



Rules:


Students cannot access raw answers.


---

# 27. AI ANALYSIS READY


Future AI features:


Analyze mistakes


Generate recommendations


Create personalized tests


Predict exam readiness



---

# 28. DATABASE REQUIREMENTS


Main models:


Exam


Question


Answer


ExamResult


StudentAnswer


QuestionCategory


DifficultyLevel



---

# 29. PERFORMANCE


Optimize:


Large question banks


Exam calculations


Statistics generation



Use:


Database indexing


Caching


Background tasks



---

# 30. FINAL EXAM PRINCIPLE


Exam system should not only check answers.


It should help students understand:


What they know.

What they don't know.

How they can improve.


The goal is better learning, not only scoring.