# DTM ONLINE ACADEMY

# ROLE AND PERMISSION ARCHITECTURE

Version: 1.0

Security Level:
Enterprise


---

# 1. PURPOSE


This document defines:

- User roles
- Permissions
- Access control rules
- Security restrictions
- Authorization logic


The permission system must protect:

- User data
- Educational content
- Payments
- Platform settings
- Administrative functions


---

# 2. ACCESS CONTROL MODEL


System uses:


RBAC

(Role Based Access Control)


Structure:


User

↓

Role

↓

Permission

↓

Resource



Example:


Teacher

↓

create_lesson

↓

Lesson


---

# 3. SYSTEM ROLES


The platform contains:


1. Super Admin


2. Admin


3. Teacher


4. Observer


5. Student



---

# 4. SUPER ADMIN ROLE


## Description


Super Admin is the highest authority.

Only Super Admin can manage the entire platform.


---

# Super Admin Permissions


## User Management


Can:


Create users


Edit users


Delete users


Deactivate users


Restore users



---

## Role Management


Can:


Create roles


Delete roles


Assign roles


Remove roles


Modify permissions



IMPORTANT:


Only Super Admin can modify Admin permissions.


---

## Admin Management


Super Admin can:


Create Admin


Remove Admin


Change Admin role


Limit Admin permissions



No other role can do this.


---

## Platform Management


Can manage:


Platform settings


Security settings


Payment settings


SEO settings


Maintenance mode


Backup system


Logs



---

## Education Management


Can manage:


Subjects


Courses


Modules


Lessons


Videos


Exams



---

## Founder Management


Can:


Add Founder


Edit Founder


Delete Founder


Change order



---

# 5. ADMIN ROLE


## Description


Admin manages daily platform operations.


---

# Admin Permissions


## Users


Can:


View students


Manage students


View teachers



Cannot:


Change Admin role


Change Super Admin


Create another Admin



---

## Education


Can:


Create courses


Edit courses


Delete courses


Manage lessons


Manage exams



---

## Payment


Can:


View payments


View subscriptions


Generate reports



Cannot:


Change payment provider settings


---

## Restrictions


Admin cannot:


Modify roles


Access Super Admin settings


Change security configuration


Delete system logs



---

# 6. TEACHER ROLE


## Description


Teacher manages educational content.


---

# Teacher Permissions


## Courses


Can:


Create own courses


Edit own courses


View own courses



Cannot:


Edit another teacher's course



---

## Lessons


Can:


Create lessons


Upload videos


Add materials


Edit own lessons



---

## Exams


Can:


Create questions


Edit own tests


View student results



---

## Restrictions


Teacher cannot:


Access admin panel


Manage users


Manage payments


Change settings


View private system information



---

# 7. OBSERVER ROLE


## Description


Observer is a read-only monitoring account.


---

# Observer Permissions


Can view:


Students statistics


Course statistics


Exam results


Platform analytics


Reports



Cannot:


Create


Edit


Delete


Approve


Change



---

# 8. STUDENT ROLE


## Description


Student uses learning platform.


---

# Student Permissions


Can:


Create profile


Buy subscription


Access lessons


Watch videos


Complete exams


View results


View ranking


Earn XP


Receive notifications



Cannot:


Access management pages


View other students private data


Modify course content



---

# 9. PERMISSION MATRIX


Legend:


✓ = Allowed


✕ = Denied



| Action | Super Admin | Admin | Teacher | Observer | Student |
|---|---|---|---|---|---|
| Manage Users | ✓ | ✓ | ✕ | ✕ | ✕ |
| Manage Admins | ✓ | ✕ | ✕ | ✕ | ✕ |
| Change Roles | ✓ | ✕ | ✕ | ✕ | ✕ |
| Manage Courses | ✓ | ✓ | Own Only | ✕ | ✕ |
| Manage Lessons | ✓ | ✓ | Own Only | ✕ | ✕ |
| Manage Exams | ✓ | ✓ | Own Only | ✕ | ✕ |
| View Reports | ✓ | ✓ | Own | ✓ | Limited |
| Manage Payments | ✓ | ✓ | ✕ | ✕ | Own |
| Manage Settings | ✓ | Limited | ✕ | ✕ | ✕ |
| Manage Founders | ✓ | ✕ | ✕ | ✕ | ✕ |
| View Lessons | ✓ | ✓ | ✓ | Limited | ✓ |
| Take Exams | ✓ | ✓ | ✕ | ✕ | ✓ |


---

# 10. DJANGO IMPLEMENTATION


Use:


Custom User Model


+

Django Permissions


+

Groups


+

Custom Permission Classes



---

# 11. PERMISSION CHECKING


Never check roles manually everywhere.



Bad:


if user.role == "admin"



Good:


Permission system:



user.has_perm(
"courses.change_course"
)



---

# 12. MIXIN SYSTEM


Create reusable mixins:


LoginRequiredMixin


RoleRequiredMixin


PermissionRequiredMixin


SuperAdminRequiredMixin


TeacherRequiredMixin


StudentRequiredMixin



---

# 13. URL PROTECTION


Every sensitive URL must be protected.


Example:


/admin-panel/users/


Requires:


permission:
manage_users



---

# 14. MENU SECURITY


The interface must hide unavailable actions.


Example:


Student:


Cannot see:


Admin Panel


Teacher Panel


Settings



Teacher:


Cannot see:


Payment Settings


User Management



---

# 15. OBJECT LEVEL PERMISSIONS


Important:


Teacher A cannot edit Teacher B content.


Example:


Teacher A:


Course 1


Teacher B:


Course 2



Teacher A:

Can edit Course 1


Cannot edit Course 2



---

# 16. SUPER ADMIN PROTECTION


Super Admin account:


Cannot be deleted by:

Admin


Teacher


Observer


Student



Super Admin changes require:


Confirmation


Password verification


Audit log



---

# 17. AUDIT REQUIREMENTS


Every permission change must create log:


Example:


User:

Super Admin


Action:

Changed Admin Permission


Old:


manage_users = false


New:


manage_users = true


Time:


Date


IP:


Address



---

# 18. ROLE CHANGE SECURITY


Role changes require:


Permission validation


Audit logging


Confirmation



---

# 19. FUTURE PERMISSION SYSTEM


Architecture must support:


Custom roles


School roles


Parent roles


Regional administrators


Content moderators


Support staff



---

# FINAL SECURITY PRINCIPLE


No user should have more access than necessary.


Follow:


Least Privilege Principle


Every action must be authorized.


Every important action must be logged.


Security comes before convenience.