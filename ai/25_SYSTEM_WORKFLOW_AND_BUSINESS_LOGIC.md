# DTM ONLINE ACADEMY

# SYSTEM WORKFLOW AND BUSINESS LOGIC REQUIREMENTS

Version: 2.0

System Type:

Educational Business Logic Management System


---

# 1. PURPOSE


Business Logic platformaning barcha jarayonlarini boshqaradi.


Asosiy jarayonlar:


- Registration
- Subscription
- Learning
- Testing
- Progress
- Ranking
- Management



---

# 2. USER REGISTRATION WORKFLOW


Process:


User opens website


↓

Reads platform information


↓

Clicks Register


↓

Fills registration form


↓

System validates data


↓

Account created


↓

Verification


↓

Student dashboard



---

# 3. REGISTRATION DATA


Required:


Full name


Phone number


Email


Password


School


Grade


Region



Optional:


Avatar



---

# 4. ACCOUNT VERIFICATION


System supports:


Phone verification


Email verification



Future:


Telegram verification



---

# 5. LOGIN WORKFLOW


User enters:


Email/Phone


Password



↓

System checks data



↓

Success:


Open dashboard



↓

Failure:


Show error message



---

# 6. PASSWORD RECOVERY


Process:


Forgot password


↓

Verification


↓

New password


↓

Login



---

# 7. SUBSCRIPTION WORKFLOW


Student wants access:



Choose plan


↓

Payment


↓

Payment verification


↓

Subscription activated


↓

Courses unlocked



---

# 8. PAYMENT LOGIC


Payment status:


PENDING


SUCCESS


FAILED


CANCELLED



---

# 9. SUBSCRIPTION EXPIRATION


System checks:


End date



If expired:


Course access blocked



Student receives:


Notification



---

# 10. COURSE ACCESS LOGIC


Student can access course if:


Subscription active


AND


Course available



Otherwise:


Show payment request



---

# 11. LEARNING WORKFLOW


Student opens course


↓

Select module


↓

Open lesson


↓

Watch video


↓

Complete lesson


↓

Take test


↓

Unlock next lesson



---

# 12. LESSON COMPLETION LOGIC


Lesson completed when:


Video watched percentage reached


OR


Teacher allows manual completion



System:


Save progress


Give XP


Update statistics



---

# 13. LESSON UNLOCK SYSTEM


Default:


Sequential learning



Example:


Lesson 1


↓

Test


↓

Lesson 2



---

# 14. TEST WORKFLOW


Student starts test


↓

Timer starts


↓

Answers questions


↓

Submit


↓

System calculates result


↓

Save history



---

# 15. TEST EVALUATION LOGIC


Calculation:


Correct answers


÷


Total questions


×


100



Example:


8 correct


10 questions



Result:


80%



---

# 16. TEST PASSING LOGIC


Default:


85%



If:


Score >= passing percentage



Then:


Pass



Else:


Failed



---

# 17. FAILED TEST LOGIC


Student can:


Retry test


Review mistakes


Repeat lesson



---

# 18. NEXT LESSON UNLOCK LOGIC


Condition:


Previous lesson completed


AND


Test passed



Then:


Next lesson available



---

# 19. PROGRESS CALCULATION


Formula:


Completed lessons


÷


Total lessons


×


100



---

# 20. STUDENT SCORE SYSTEM


Student points:


XP



Sources:


Completed lessons


Passed tests


Achievements


Daily activity



---

# 21. XP RULES


Example:


Lesson completed:


+10 XP



Test passed:


+20 XP



High score:


+50 XP



---

# 22. LEVEL SYSTEM


Example:


Level 1:


0-100 XP



Level 2:


101-300 XP



Level increases automatically.



---

# 23. LEADERBOARD LOGIC


Ranking calculated by:


XP


Test scores


Activity



---

# 24. RANKING UPDATE


When:


Student receives XP



System:


Recalculates position



---

# 25. ACHIEVEMENT SYSTEM


Examples:


First lesson completed


First test passed


7 day streak


Top student



---

# 26. TEACHER WORKFLOW


Teacher:


Creates course


↓

Uploads lessons


↓

Creates tests


↓

Sends approval request


↓

Admin reviews


↓

Published



---

# 27. COURSE APPROVAL LOGIC


Status:


DRAFT


↓

REVIEW


↓

APPROVED


↓

PUBLISHED



---

# 28. ADMIN WORKFLOW


Admin:


Manages users


Reviews content


Checks reports


Monitors activity



---

# 29. SUPER ADMIN WORKFLOW


Super Admin:


Controls:


Roles


Permissions


Security


System settings



---

# 30. ROLE CHANGE LOGIC


Important:



Only Super Admin can:


Change roles



Every change:


Saved in Audit Log



---

# 31. FOUNDER MANAGEMENT WORKFLOW


Super Admin:


Add founder


↓

Edit information


↓

Remove founder



Changes appear:


Landing page



---

# 32. NOTIFICATION WORKFLOW


Events:


New lesson


Test result


Payment


Achievement



↓

Notification created



↓

User receives



---

# 33. AUTOMATIC SYSTEM TASKS


Background jobs:


Check subscriptions


Generate reports


Update ranking


Send reminders



---

# 34. BACKGROUND PROCESSING


Use:


Celery


Redis



For:


Heavy tasks



---

# 35. DATA FLOW


User action


↓

View


↓

Service layer


↓

Database


↓

Response



---

# 36. ERROR HANDLING


Every process:


Validate


Catch errors


Log event


Show friendly message



---

# 37. SECURITY WORKFLOW


Every request:


Authentication


↓

Permission check


↓

Validation


↓

Action


↓

Logging



---

# 38. BUSINESS RULES


Rules:


Students cannot bypass lessons


Teachers cannot change roles


Admins cannot control permissions


Only authorized users manage data



---

# 39. FUTURE BUSINESS LOGIC


Support:


AI recommendations


Mobile application


Corporate education


Multiple exams



---

# FINAL SYSTEM PRINCIPLE


Every action in the platform must follow a clear rule:


User action

↓

Validation

↓

Business logic

↓

Database update

↓

Result


The system must always be predictable, secure and scalable.