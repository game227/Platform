# DTM ONLINE ACADEMY

# TEACHER PANEL AND CONTENT MANAGEMENT REQUIREMENTS

Version: 1.0

System Type:

Educational Content Management System


---

# 1. PURPOSE


Teacher Panel o‘qituvchilarga o‘z ta’lim materiallarini yaratish va boshqarish imkonini beradi.


Asosiy vazifalar:


- Kurs yaratish
- Dars joylash
- Test tuzish
- O‘quvchilarni kuzatish
- Natijalarni tahlil qilish



---

# 2. TEACHER PANEL ARCHITECTURE


Separate dashboard:


URL:


/teacher/



Interface:


Professional Education Dashboard



---

# 3. TEACHER ACCESS RULES


Teacher faqat:


O‘z kurslari


O‘z darslari


O‘z testlari


O‘z o‘quvchilari



ustida ishlay oladi.



---

# 4. TEACHER CANNOT ACCESS


Teacher:


✗ Payment management


✗ User roles


✗ Admin settings


✗ Security settings


✗ System configuration



---

# 5. TEACHER DASHBOARD HOME


Main cards:


My Courses


Students Count


Lessons Count


Average Score


Course Progress



---

# 6. COURSE MANAGEMENT


Teacher can:


Create course


Edit course


Submit course


View course statistics



---

# 7. COURSE CREATION FORM


Fields:


Course title


Description


Subject


Level


Thumbnail


Duration


Requirements



---

# 8. COURSE STATUS FLOW


Teacher creates:


DRAFT



↓

Submit for review



↓

Admin approval



↓

Published



---

# 9. COURSE REVIEW SYSTEM


Admin checks:


Content quality


Description


Lessons


Tests


Materials



---

# 10. MODULE MANAGEMENT


Teacher can create:


Course modules



Example:


Mathematics Course


Module 1:


Algebra


Module 2:


Geometry



---

# 11. LESSON MANAGEMENT


Teacher can:


Create lesson


Edit lesson


Change order


Attach materials



---

# 12. LESSON STRUCTURE


Lesson contains:


Title


Description


Video


PDF materials


Homework


Duration



---

# 13. VIDEO MANAGEMENT


Teacher can:


Upload video


Change video


Add preview



Restrictions:


File size limit


Format validation



---

# 14. DOCUMENT MANAGEMENT


Support:


PDF


DOCX


Images



Teacher can:


Upload


Delete own files


Update materials



---

# 15. LESSON ORDER SYSTEM


Teacher controls:


Lesson sequence



Example:


Lesson 1


Lesson 2


Lesson 3



---

# 16. STUDENT PROGRESS VIEW


Teacher can see:


Students


Completed lessons


Exam results


Activity



---

# 17. STUDENT ANALYTICS


Display:


Average score


Weak topics


Completion rate


Learning activity



---

# 18. EXAM CREATION SYSTEM


Teacher can create:


Practice tests


Topic tests


Final exams



---

# 19. QUESTION CREATION


Fields:


Question text


Image


Answers


Correct answer


Difficulty



---

# 20. QUESTION DIFFICULTY


Levels:


Easy


Medium


Hard



---

# 21. TEST SETTINGS


Teacher controls:


Number of questions


Time limit


Difficulty


Attempts



---

# 22. PASSING SCORE SYSTEM


Default:


85%



Teacher cannot permanently change system value.



Allowed:


Request custom score


Admin approval



---

# 23. AUTOMATIC RESULT ANALYSIS


After exam:


System calculates:


Score


Percentage


Correct answers


Wrong answers



---

# 24. COURSE ANALYTICS


Teacher sees:


Views


Students count


Completion rate


Average score



---

# 25. LESSON ANALYTICS


Display:


Views


Average watching time


Completion percentage



---

# 26. QUESTION ANALYTICS


Analyze:


Most difficult questions


Common mistakes


Success percentage



---

# 27. FEEDBACK SYSTEM


Students can leave:


Rating


Comment


Suggestions



Teacher can:


View feedback


Reply



---

# 28. ANNOUNCEMENT SYSTEM


Teacher can send:


Course announcements


Lesson updates



Only own students.



---

# 29. TEACHER PROFILE


Display:


Name


Photo


Specialization


Experience


Courses



---

# 30. TEACHER VERIFICATION


Future system:


Teacher documents


Certificate upload


Admin approval



---

# 31. CONTENT QUALITY CONTROL


System checks:


Empty lessons


Missing materials


Invalid files



---

# 32. TEACHER NOTIFICATIONS


Teacher receives:


Course approved


Course rejected


New student


Student feedback



---

# 33. TEACHER STATISTICS REPORT


Generate:


Monthly report


Course report


Student report



---

# 34. TEACHER SECURITY


Rules:


Teacher only edits own content.


Every action logged.


No permission escalation.



---

# 35. FUTURE AI FEATURES


AI Teacher Assistant:


Generate questions


Analyze students


Suggest improvements


Create lesson plans



---

# 36. FUTURE COLLABORATION


Support:


Multiple teachers per course


Teacher teams


Content editors



---

# FINAL TEACHER PANEL PRINCIPLE


Teacher Panel should allow teachers to focus on one thing:


Creating high-quality education content.


The system handles management, analytics and automation.