# DTM ONLINE ACADEMY

# DATABASE ARCHITECTURE REQUIREMENTS

Version: 1.0

Database System:

PostgreSQL


---

# 1. PURPOSE


Database Architecture platformadagi barcha ma’lumotlarni:


- Secure
- Organized
- Scalable
- Fast


ko‘rinishda saqlash uchun yaratiladi.



---

# 2. DATABASE TECHNOLOGY


Primary Database:


PostgreSQL



ORM:


Django ORM



---

# 3. DATABASE DESIGN PRINCIPLES


Follow:


Normalization


Data integrity


Foreign key relations


Index optimization


Security



---

# 4. MAIN DATABASE MODULES


Database quyidagi asosiy qismlarga bo‘linadi:


1. Accounts


2. Education


3. Examination


4. Payment


5. Gamification


6. Analytics


7. Notification


8. System



---

# 5. USER MANAGEMENT DATABASE


Application:


accounts



Main model:


CustomUser



---

# 6. CUSTOM USER MODEL


Fields:


id


username


email


phone


password


first_name


last_name


avatar


role


school


grade


region


is_active


is_verified


created_at


updated_at



---

# 7. ROLE MODEL


Model:


Role



Fields:


name


description


permissions


created_at



Roles:


SUPER_ADMIN


ADMIN


TEACHER


STUDENT


OBSERVER



---

# 8. PERMISSION MODEL


Fields:


name


codename


description



Example:


course_create


course_delete


payment_manage



---

# 9. USER ROLE RELATION


Relation:


User


↓

Role


↓

Permission



---

# 10. SUBJECT DATABASE


Application:


subjects



Model:


Subject



Fields:


name


slug


description


image


is_active


created_at



Example:


Mathematics


Physics


History



---

# 11. COURSE DATABASE


Application:


courses



Model:


Course



Fields:


title


slug


description


subject


teacher


thumbnail


level


duration


price


status


created_at


updated_at



---

# 12. COURSE STATUS


Options:


DRAFT


REVIEW


PUBLISHED


ARCHIVED



---

# 13. MODULE DATABASE


Model:


CourseModule



Fields:


course


title


description


order_number



---

# 14. LESSON DATABASE


Application:


lessons



Model:


Lesson



Fields:


module


title


description


video


duration


order_number


is_preview


created_at



---

# 15. LESSON MATERIAL MODEL


Fields:


lesson


file


title


type


uploaded_at



Types:


PDF


DOCUMENT


IMAGE



---

# 16. STUDENT COURSE ENROLLMENT


Model:


Enrollment



Purpose:


Student kursga qo‘shilishini saqlash.



Fields:


student


course


progress


joined_at


completed_at



---

# 17. STUDENT LESSON PROGRESS


Model:


LessonProgress



Fields:


student


lesson


watched_percentage


is_completed


completed_at



---

# 18. EXAM DATABASE


Application:


exams



Model:


Exam



Fields:


title


description


type


course


module


lesson


duration


passing_score


attempt_limit


is_active



---

# 19. QUESTION DATABASE


Model:


Question



Fields:


exam


text


image


difficulty


points


created_at



---

# 20. ANSWER DATABASE


Model:


Answer



Fields:


question


text


is_correct



---

# 21. STUDENT EXAM RESULT


Model:


ExamResult



Fields:


student


exam


score


percentage


passed


time_spent


attempt_number


created_at



---

# 22. STUDENT ANSWER HISTORY


Model:


StudentAnswer



Fields:


student


question


answer


is_correct


created_at



---

# 23. PAYMENT DATABASE


Application:


payments



Model:


Payment



Fields:


student


amount


currency


method


transaction_id


status


created_at



---

# 24. SUBSCRIPTION DATABASE


Model:


Subscription



Fields:


student


plan


start_date


end_date


status



---

# 25. SUBSCRIPTION PLAN MODEL


Fields:


name


price


duration_days


description


features


is_active



---

# 26. GAMIFICATION DATABASE


Application:


gamification



Models:


XPHistory


Level


Badge


UserBadge


Achievement



---

# 27. XP HISTORY MODEL


Fields:


user


amount


reason


created_at



---

# 28. LEVEL MODEL


Fields:


name


required_xp


icon


description



---

# 29. BADGE MODEL


Fields:


name


description


icon


condition



---

# 30. LEADERBOARD DATABASE


Application:


leaderboard



Model:


Ranking



Fields:


student


xp


score


position


updated_at



---

# 31. NOTIFICATION DATABASE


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

# 32. ANALYTICS DATABASE


Models:


StudentActivity


CourseStatistic


ExamStatistic


RevenueStatistic



---

# 33. AUDIT LOG DATABASE


Model:


AuditLog



Fields:


user


action


object_type


object_id


ip_address


created_at



---

# 34. DATABASE RELATION OVERVIEW



User

|

├── Enrollment

|       |

|       └── Course

|

├── ExamResult

|

├── Subscription

|

├── XPHistory

|

├── Notification

|

└── Ranking



Course

|

├── Module

|

└── Lesson

        |

        └── Exam



---

# 35. INDEX OPTIMIZATION


Create indexes for:


User email


User role


Course slug


Lesson order


Exam student


Payment status


Created dates



---

# 36. DATA INTEGRITY


Use:


Foreign keys


Constraints


Unique fields


Validation



---

# 37. DATABASE SECURITY


Rules:


No direct user access


Encrypted backups


Limited permissions


Secure credentials



---

# 38. FUTURE SCALABILITY


Architecture supports:


More subjects


More teachers


More students


Mobile apps


AI analytics


Multiple languages



---

# 39. FINAL DATABASE PRINCIPLE


Database must support:


Current platform requirements


Future expansion


High user count


Secure data management


The database is the foundation of DTM Online Academy.