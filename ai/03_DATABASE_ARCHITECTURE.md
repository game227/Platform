# DTM ONLINE ACADEMY

## DATABASE ARCHITECTURE DOCUMENT

Version: 1.0

Database:
PostgreSQL

Framework:
Django ORM


---

# 1. DATABASE DESIGN PRINCIPLES


Database quyidagi tamoyillar asosida quriladi:


- Normalized structure
- Scalability
- Performance
- Security
- Data integrity
- Easy maintenance


Never duplicate important data.


Use:

- ForeignKey
- OneToOneField
- ManyToManyField

correctly.


Optimize queries using:

- select_related()
- prefetch_related()


Create indexes where needed.


---

# 2. MAIN DATABASE MODULES


Database quyidagi asosiy qismlarga bo‘linadi:



accounts

core

subjects

courses

lessons

exams

payments

dashboard

leaderboard

gamification

founders

notifications

analytics

logs

settings



---

# 3. USER MANAGEMENT DATABASE


## Custom User Model


Application:

accounts


Model:

User


Fields:


id

UUID primary key


first_name


last_name


email


phone


password


avatar


date_of_birth


region


school


grade


role


is_active


is_verified


created_at


updated_at



Relations:


User

↓

Profile

↓

Progress

↓

Subscription

↓

Results


---

# 4. ROLE SYSTEM


Model:

Role


Purpose:

Dynamic permission management.


Fields:


id


name


description


created_at



Example data:


Super Admin


Admin


Teacher


Student


Observer


---

# 5. PERMISSION SYSTEM


Model:

Permission


Fields:


id


name


codename


description


created_at



Example:


manage_users


create_course


delete_course


change_settings


view_reports



Relation:


Role

ManyToMany

Permission


---

# 6. USER ROLE RELATION


Model:

UserRole


Fields:


user


role


assigned_by


assigned_at



Important:


Only Super Admin can modify Admin roles.


---

# 7. USER PROFILE


Model:

Profile


Fields:


user


avatar


bio


region


school


grade


telegram


instagram


created_at


updated_at


---

# 8. SUBJECT SYSTEM


Application:

subjects


Model:

Subject


Fields:


id


name


slug


description


image


is_active


created_at



Example:


Mathematics


Physics


Mother Language


History



---

# 9. COURSE SYSTEM


Application:

courses


Model:

Course


Fields:


id


subject


teacher


title


slug


description


thumbnail


level


duration


price


is_active


created_at


updated_at



Relations:


Subject

↓

Course

↓

Lessons


---

# 10. COURSE CATEGORY


Model:

CourseCategory


Fields:


name


slug


description



Example:


Mandatory Subjects


Special Subjects


Practice Courses


---

# 11. LESSON SYSTEM


Application:

lessons


Model:

Lesson


Fields:


course


title


slug


description


video


duration


order_number


is_free


is_active


created_at



Relations:


Course

↓

Module

↓

Lesson


---

# 12. MODULE SYSTEM


Model:

Module


Fields:


course


title


description


order_number


created_at



Example:


Algebra


Module 1


---

# 13. VIDEO MANAGEMENT


Model:

Video


Fields:


lesson


file


url


duration


quality


size


created_at



Future support:


- YouTube
- Cloud storage
- CDN


---

# 14. EXAM SYSTEM


Application:

exams


Main models:


Exam


Question


Answer


ExamResult



---

# 15. EXAM MODEL


Fields:


lesson


title


description


passing_score


time_limit


attempt_limit


random_questions


show_result


is_active



Important:


passing_score database orqali boshqariladi.



---

# 16. QUESTION MODEL


Fields:


exam


question_text


image


order_number


points


created_at



---

# 17. ANSWER MODEL


Fields:


question


answer_text


is_correct


created_at



---

# 18. EXAM RESULT


Model:

ExamResult


Fields:


student


exam


score


percentage


passed


attempt_number


completed_at



---

# 19. QUESTION HISTORY


Model:

StudentAnswer


Fields:


student


question


selected_answer


is_correct


created_at



Purpose:


Student xatolarini analiz qilish.



---

# 20. PLATFORM SETTINGS


Application:

core/settings


Main model:


PlatformSetting



Purpose:


Kodga tegmasdan platformani boshqarish.



Fields:


key


value


type


description


updated_by


updated_at



Example:


learning.passing_score


80


learning.max_attempt


3


payment.monthly_price


50000



---

# 21. ADVANCED SETTINGS STRUCTURE


Settings priority:



Lesson Setting


↓

Course Setting


↓

Global Setting



Highest priority:

Lesson


---

# 22. COURSE SETTINGS


Model:


CourseSetting



Fields:


course


passing_score


allow_retry


max_attempt


unlock_rule



---

# 23. LESSON SETTINGS


Model:


LessonSetting



Fields:


lesson


passing_score


time_limit


max_attempt


show_answers



---

# 24. PAYMENT SYSTEM


Application:

payments



Models:


Subscription


Payment


Transaction



---

# 25. SUBSCRIPTION MODEL


Fields:


student


plan


start_date


end_date


status


created_at



Status:


ACTIVE


EXPIRED


CANCELLED



---

# 26. PAYMENT MODEL


Fields:


user


amount


payment_method


transaction_id


status


created_at



---

# 27. GAMIFICATION DATABASE


Application:

gamification



Models:


XPHistory


Level


Badge


UserBadge



---

# 28. XP HISTORY


Fields:


user


amount


reason


created_at



Example:


Completed lesson

+20 XP



Passed exam

+50 XP



---

# 29. LEVEL SYSTEM


Model:


Level



Fields:


name


required_xp


reward



---

# 30. BADGE SYSTEM


Fields:


name


description


icon


condition



Example:


First Exam


100 Lessons


Top Student



---

# 31. LEADERBOARD


Application:

leaderboard



Model:


Ranking



Fields:


user


xp


position


updated_at



---

# 32. FOUNDER SYSTEM


Application:

founders



Model:


Founder



Fields:


name


photo


position


biography


skills


experience


social_links


display_order


is_active


created_at



---

# 33. NOTIFICATION SYSTEM


Application:

notifications



Model:


Notification



Fields:


user


title


message


type


is_read


created_at



---

# 34. AUDIT LOG SYSTEM


Application:

logs



Model:


AuditLog



Fields:


user


action


model_name


object_id


old_value


new_value


ip_address


device


created_at



Purpose:


Kim nima qilganini kuzatish.


---

# 35. SOFT DELETE SYSTEM


Important models:


User

Course

Lesson

Exam

Founder



Fields:


is_deleted


deleted_at


deleted_by



---

# 36. ANALYTICS DATABASE


Application:

analytics



Models:


StudentActivity


CourseStatistic


PlatformStatistic



---

# 37. INDEXING STRATEGY


Create indexes on:


User.email


User.phone


Course.slug


Lesson.course


Exam.lesson


Payment.transaction_id


Subscription.status



---

# 38. DATABASE SECURITY


Rules:


Never expose database IDs.


Use UUID.


Validate all inputs.


Protect sensitive information.


Encrypt sensitive data.


---

# 39. BACKUP STRATEGY


Daily backup:


Database


Media


Configuration



Backup storage:


Local


Cloud


---

# 40. FUTURE READY


Database must support:


AI recommendation system


Mobile application


Parent accounts


School accounts


Live classes


Certificates


Multiple academic years


Multiple exam systems



---

# FINAL DATABASE PRINCIPLE


Database should not only solve today's requirements.


It must support future growth.

Build for thousands of users.

Build for millions of records.

Build for long-term evolution.