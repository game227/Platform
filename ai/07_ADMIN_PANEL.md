# DTM ONLINE ACADEMY

# CUSTOM ADMIN PANEL REQUIREMENTS

Version: 1.0

Panel Type:

Enterprise Management Dashboard


---

# 1. PURPOSE


Admin Panel is a separate management system for controlling the entire platform.


IMPORTANT:


Do NOT use Django Default Admin as the main interface.


Create a completely custom Admin Dashboard.


The interface must look like a professional SaaS management system.


---

# 2. ADMIN PANEL USERS


Admin Panel can be accessed by:


1. Super Admin


2. Admin



Other roles:


Teacher

Student

Observer


must use their own dashboards.



---

# 3. ADMIN PANEL STRUCTURE


Main layout:


Sidebar

+

Top Navigation

+

Content Area



---

# 4. SIDEBAR MENU


Menu items:


Dashboard


Users


Teachers


Students


Courses


Subjects


Lessons


Exams


Payments


Subscriptions


Leaderboard


Gamification


Founders


Notifications


Reports


Analytics


Settings


Logs


Backup



---

# 5. SUPER ADMIN DASHBOARD


Super Admin sees:


## Platform Overview


Cards:


Total Users


Active Students


Teachers


Courses


Lessons


Monthly Revenue


Active Subscriptions


Average Exam Score



---

# 6. ANALYTICS DASHBOARD


Display charts:


User Growth


Revenue Growth


Course Completion


Exam Performance


Student Activity


Subscription Statistics



Chart types:


Line Chart


Bar Chart


Pie Chart


Area Chart



---

# 7. USER MANAGEMENT


Module:


Users



Features:


Search users


Filter users


View profile


Edit user


Deactivate user


Restore user


View activity



---

# 8. ROLE MANAGEMENT


Only Super Admin.


Features:


Create role


Edit role


Delete role


Assign permissions


Remove permissions



Example:


Admin


Teacher


Observer



---

# 9. ADMIN SECURITY RULE


IMPORTANT:


Admin cannot:


Change Admin roles


Create Super Admin


Modify permissions


Access Security Settings



Only Super Admin can perform these actions.


---

# 10. STUDENT MANAGEMENT


Features:


View students


Search students


Filter by:


Region


School


Grade


Subscription


Activity



Student profile shows:


Name


School


Progress


XP


Level


Rank


Completed lessons


Exam results


Subscription status



---

# 11. TEACHER MANAGEMENT


Features:


Create teacher


Edit teacher


Deactivate teacher


View courses


View performance



Teacher profile:


Name


Subjects


Courses


Students count


Average rating



---

# 12. SUBJECT MANAGEMENT


CRUD:


Create


Read


Update


Delete



Fields:


Name


Description


Image


Status



---

# 13. COURSE MANAGEMENT


Features:


Create course


Edit course


Delete course


Assign teacher


Manage modules



Course information:


Title


Subject


Teacher


Duration


Level


Status


Students count



---

# 14. LESSON MANAGEMENT


Features:


Create lesson


Edit lesson


Delete lesson


Upload video


Attach materials



Lesson settings:


Passing score


Time limit


Retry limit



---

# 15. EXAM MANAGEMENT


Admin can manage:


Exam


Questions


Answers


Results



Features:


Create exam


Edit exam


Activate/deactivate


Analyze results



---

# 16. TEST SETTINGS MANAGEMENT


Important:


Passing score must not be hardcoded.


Admin can change:


Global passing score


Course passing score


Lesson passing score



Priority:


Lesson


↓

Course


↓

Global



---

# 17. PAYMENT MANAGEMENT


Features:


View transactions


View subscriptions


View revenue


Export reports



Information:


User


Amount


Payment method


Status


Date



---

# 18. SUBSCRIPTION MANAGEMENT


Features:


View active subscriptions


Expired subscriptions


Cancel subscription


Extend subscription


Manual activation



---

# 19. PLATFORM SETTINGS


Main module.


Categories:


## General


Platform name


Logo


Contact information


Social links



---

## Learning Settings


Passing score


Test attempts


Lesson unlock rules


XP values



---

## Payment Settings


Price


Currency


Payment providers



---

## Security Settings


Password policy


Session timeout


Login protection



---

## SEO Settings


Title


Description


Keywords


Sitemap



---

# 20. FOUNDER MANAGEMENT


Only Super Admin.


Features:


Add founder


Edit founder


Delete founder


Change order


Activate/deactivate



Fields:


Photo


Name


Position


Biography


Experience


Social links



---

# 21. GAMIFICATION MANAGEMENT


Manage:


XP rules


Levels


Badges


Achievements



Example:


Complete lesson:


+20 XP



Pass exam:


+50 XP



---

# 22. LEADERBOARD MANAGEMENT


Settings:


Ranking method


Update frequency


Filters


Visibility



---

# 23. NOTIFICATION MANAGEMENT


Admin can:


Create notification


Send notification


Schedule notification



Types:


System


Education


Payment


Promotion



---

# 24. REPORT SYSTEM


Generate reports:


Users report


Revenue report


Course report


Exam report


Teacher report



Export:


CSV


Excel


PDF



---

# 25. AUDIT LOG PANEL


Super Admin only.


Shows:


Who


What


When


Where



Example:


User:


Admin



Action:


Deleted Course



Time:


2026-07-15



IP:


Address



---

# 26. BACKUP MANAGEMENT


Features:


Create backup


Download backup


Restore backup


Schedule backup



Backup:


Database


Media


Configuration



---

# 27. MAINTENANCE MODE


Super Admin can enable:


Maintenance page


Custom message


Allowed users



---

# 28. SEARCH SYSTEM


Global admin search:


Users


Courses


Lessons


Payments


Logs



---

# 29. FILTER SYSTEM


Every table must support:


Search


Sort


Filter


Pagination



---

# 30. RESPONSIVE ADMIN PANEL


Must work on:


Desktop


Laptop


Tablet


Mobile



---

# 31. SECURITY REQUIREMENTS


Admin panel must use:


Authentication


Authorization


CSRF protection


Permission checking


Audit logging


Rate limiting



---

# 32. PERFORMANCE REQUIREMENTS


Optimize:


Database queries


Large tables


Images


Reports



Use:


Pagination


Caching


Background tasks when needed



---

# 33. UI REQUIREMENTS


Admin panel style:


Professional SaaS dashboard.



Must contain:


Cards


Charts


Tables


Modern sidebar


Clean forms


Dark mode


Light mode



---

# 34. FINAL ADMIN PRINCIPLE


Admin Panel is the control center of the entire platform.


It must be:


Powerful

Secure

Simple

Fast

Scalable


Only authorized users can perform sensitive actions.