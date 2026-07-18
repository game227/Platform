# DTM ONLINE ACADEMY

# STUDENT PANEL AND LEARNING EXPERIENCE REQUIREMENTS

Version: 2.0

System Type:

Student Learning Management System


---

# 1. PURPOSE


Student Panel o‘quvchilarga DTM fanlarini online o‘rganish imkonini beradi.


Asosiy maqsad:


- Istalgan joydan ta'lim olish
- Mavzularni bosqichma-bosqich o‘rganish
- Test orqali bilimni tekshirish
- Natijalarni kuzatish
- Reyting orqali motivatsiya olish



---

# 2. STUDENT PANEL ARCHITECTURE


Separate dashboard:


URL:


/student/



Interface:


Modern Learning Dashboard



---

# 3. STUDENT DASHBOARD HOME


Main sections:


Profile


My Courses


Progress


Tests


Leaderboard


Achievements


Notifications



---

# 4. DASHBOARD MAIN CARDS


Display:


Current Level


XP Points


Ranking Position


Subscription Status


Completed Lessons


Average Score



---

# 5. STUDENT PROFILE


Profile information:


Avatar


Full name


Phone


Email


School


Grade


Region



---

# 6. LEARNING STATISTICS


Student sees:


Total study time


Completed lessons


Completed exams


Average score


Learning streak



---

# 7. COURSE DISCOVERY SYSTEM


Student can:


Browse subjects


Search courses


Filter courses


View teacher information



---

# 8. COURSE DETAIL PAGE


Contains:


Course title


Description


Teacher


Modules


Lessons


Duration


Rating



---

# 9. COURSE ENROLLMENT


Flow:


Student chooses course


↓

Subscription check


↓

Access granted


↓

Learning starts



---

# 10. LESSON LEARNING SYSTEM


Lesson contains:


Video


Description


Materials


Notes


Practice test



---

# 11. VIDEO LESSON EXPERIENCE


Features:


Video player


Playback control


Progress tracking


Continue watching



---

# 12. LESSON COMPLETION LOGIC


When student finishes lesson:


System:


Marks completed


Adds XP


Updates progress


Unlocks next content



---

# 13. CONTENT UNLOCK SYSTEM


Learning order:


Lesson 1


↓

Mini test


↓

Lesson 2 unlock



---

# 14. TOPIC TEST SYSTEM


After topic completion:


Student takes test.



Example:


5 lessons completed


↓

10 question test



---

# 15. TEST PASSING RULE


Default:


85%



Example:


Score:


90%


Result:


Next lesson unlocked



---

# 16. PASSING PERCENTAGE MANAGEMENT


Setting stored in database.



Can be changed by:


Super Admin


Admin (if permission granted)



Teacher:


Cannot change global value.



---

# 17. EXAM EXPERIENCE


Student sees:


Timer


Question number


Progress bar


Answer options



---

# 18. EXAM RESULT PAGE


Display:


Total score


Percentage


Correct answers


Wrong answers


Time spent


Recommendations



---

# 19. MISTAKE ANALYSIS


Student can review:


Wrong questions


Correct explanation


Related lessons



---

# 20. PERSONAL PROGRESS SYSTEM


Track:


Subject progress


Course progress


Exam improvement



Example:


Mathematics:


45% completed



---

# 21. SUBJECT PERFORMANCE


Student sees:


Strong subjects


Weak subjects


Recommended topics



---

# 22. GAMIFICATION DISPLAY


Show:


XP


Level


Badges


Achievements


Streak



---

# 23. DAILY LEARNING STREAK


System tracks:


Daily activity



Rewards:


XP


Badges


Achievements



---

# 24. LEADERBOARD SYSTEM


Ranking based on:


XP


Exam scores


Activity



Display:


Global ranking


Subject ranking


Friend ranking (future)



---

# 25. MINI GAME SECTION


Educational games:


Memory game


Quiz challenge


Speed test


Logic tasks



Purpose:


Learning + motivation



---

# 26. SUBSCRIPTION MANAGEMENT


Student can:


View plan


Check expiration


Renew subscription


View payment history



---

# 27. NOTIFICATION CENTER


Receive:


New lessons


Exam reminders


Achievements


Subscription alerts



---

# 28. SEARCH SYSTEM


Search:


Courses


Lessons


Topics


Tests



---

# 29. MOBILE EXPERIENCE


Student interface must support:


Phone


Tablet


Desktop



---

# 30. STUDENT SETTINGS


Manage:


Profile


Password


Notifications


Theme



---

# 31. FAVORITE SYSTEM


Future feature:


Save:


Courses


Lessons


Questions



---

# 32. NOTES SYSTEM


Student can:


Create personal notes


Save important information


Review later



---

# 33. LEARNING HISTORY


Store:


Viewed lessons


Completed tests


Activity timeline



---

# 34. AI STUDENT ASSISTANT PREPARATION


Future:


AI explains topics


Suggests lessons


Creates study plans



---

# 35. STUDENT SECURITY


Rules:


Student can only access own data.


Cannot modify scores.


Cannot bypass tests.



---

# 36. PERFORMANCE REQUIREMENTS


Student panel must:


Load fast


Support many users


Use caching


Optimize media



---

# FINAL STUDENT EXPERIENCE PRINCIPLE


Student should feel:


"I know what to learn, what I achieved, and what I need to improve."


The platform must transform learning from a difficult process into an organized and motivating journey.