# DTM ONLINE ACADEMY

# ADMIN PANEL AND MANAGEMENT SYSTEM REQUIREMENTS

Version: 1.0

System Type:

Custom Educational Management Dashboard


---

# 1. PURPOSE


Admin Panel platformani boshqarish uchun alohida tizim hisoblanadi.


Maqsad:


- Foydalanuvchilarni boshqarish
- Kurslarni nazorat qilish
- To‘lovlarni boshqarish
- Statistikalarni ko‘rish
- Tizim sozlamalarini boshqarish



---

# 2. ADMIN PANEL ARCHITECTURE


Separate system:


Frontend:


Custom Dashboard UI



Backend:


Django Admin Services



URL:


/dashboard/


or


/management/



---

# 3. ROLE HIERARCHY


Highest:


SUPER ADMIN


↓


ADMIN


↓


TEACHER


↓


STUDENT


OBSERVER



---

# 4. SUPER ADMIN ROLE


Super Admin barcha tizim ustidan nazorat qiladi.



Permissions:


✓ Manage all users


✓ Change roles


✓ Manage permissions


✓ Manage admins


✓ Manage payments


✓ Manage system settings


✓ Manage founders


✓ View security logs


✓ Access all analytics



---

# 5. SUPER ADMIN PROTECTION


Rules:


Super Admin:


Cannot be deleted


Cannot lose permissions


Cannot be modified by Admin


All critical actions logged



---

# 6. ADMIN ROLE


Admin platforma boshqaruvchisi.


Permissions:


✓ Manage students


✓ Manage teachers


✓ Manage courses


✓ Review content


✓ View statistics


✓ Manage reports



Cannot:


✗ Change roles


✗ Create Super Admin


✗ Change permissions


✗ Access security settings



---

# 7. TEACHER ROLE


Teacher o‘z ta’lim kontentini boshqaradi.


Permissions:


✓ Create lessons


✓ Upload materials


✓ Create tests


✓ View own students


✓ View course analytics



Cannot:


✗ Manage payments


✗ Manage users


✗ Access admin settings



---

# 8. OBSERVER ROLE


Observer faqat kuzatadi.


Permissions:


✓ View statistics


✓ View reports


✓ Monitor activity



Cannot:


✗ Edit data


✗ Delete data


✗ Create content



---

# 9. STUDENT ROLE


Student:


✓ Watch lessons


✓ Complete tests


✓ View progress


✓ Join leaderboard



Cannot:


✗ Access management panels



---

# 10. DASHBOARD HOME


Main statistics:


Total students


Active students


Teachers


Courses


Revenue


System status



---

# 11. USER MANAGEMENT


Admin can view:


Students


Teachers


Observers



Information:


Name


Email


Phone


Status


Registration date



---

# 12. USER ACTIONS


Available:


View profile


Block user


Activate user


Reset password



---

# 13. ROLE MANAGEMENT


Only Super Admin.


Actions:


Create role


Edit role


Delete role


Assign permissions



---

# 14. PERMISSION MANAGEMENT


Super Admin controls:


Model permissions


Feature permissions


Custom permissions



---

# 15. COURSE MANAGEMENT


Admin can:


Approve courses


Reject courses


Edit information


Archive courses



---

# 16. LESSON MANAGEMENT


Manage:


Videos


Documents


Materials


Order



---

# 17. EXAM MANAGEMENT


Manage:


Questions


Answers


Difficulty


Passing percentage



---

# 18. PASSING SCORE SETTINGS


Important:


Passing percentage database orqali boshqariladi.


Example:


Default:


85%



Super Admin/Admin setting orqali o‘zgartirish mumkin.



Example:


80%


85%


90%



---

# 19. PAYMENT MANAGEMENT


View:


Payments


Subscriptions


Revenue



Actions:


Verify payment


Check history


Generate reports



---

# 20. SUBSCRIPTION MANAGEMENT


Manage:


Plans


Prices


Duration


Discounts



---

# 21. ANALYTICS DASHBOARD


Display:


Student growth


Course statistics


Exam results


Revenue


Activity



---

# 22. CONTENT MODERATION


Review:


Courses


Lessons


Comments


Materials



---

# 23. FOUNDER MANAGEMENT


Section:


Platform founders



Fields:


Name


Photo


Role


Biography


Social links



---

# 24. FOUNDER PERMISSIONS


Only Super Admin:


Add founder


Edit founder


Remove founder



Admin:


View only



---

# 25. NOTIFICATION MANAGEMENT


Admin can:


Create announcement


Send messages


Schedule notifications



---

# 26. SYSTEM SETTINGS


Super Admin only:


Platform name


Logo


Colors


Subscription price


Security settings


Email settings



---

# 27. AUDIT LOG SYSTEM


Record:


Who


Changed what


When


IP address



Example:


Admin changed course title.



---

# 28. BACKUP MANAGEMENT


Super Admin:


Create backup


Restore backup


View backup history



---

# 29. SECURITY MONITORING


Show:


Failed logins


Suspicious activity


Permission changes



---

# 30. ADMIN PANEL UI COMPONENTS


Components:


Sidebar


Dashboard cards


Tables


Charts


Filters


Search


Modal windows



---

# 31. SEARCH SYSTEM


Search:


Users


Courses


Payments


Reports



---

# 32. FILTER SYSTEM


Filter by:


Date


Role


Status


Subject


Activity



---

# 33. EXPORT SYSTEM


Export:


Users


Payments


Reports


Analytics



Formats:


CSV


Excel


PDF



---

# 34. PERFORMANCE REQUIREMENTS


Admin panel:


Fast loading


Pagination


Query optimization


Caching



---

# 35. SECURITY RULES


Every action:


Authenticate


Check permission


Create log



---

# 36. FUTURE FEATURES


Support:


AI admin assistant


Automatic reports


Advanced analytics


Mobile admin app



---

# FINAL ADMIN PANEL PRINCIPLE


Admin Panel should provide:

Complete control

Clear visibility

Secure management

Easy operation


Only authorized users can change important system data.