# DTM ONLINE ACADEMY

# PAYMENT AND SUBSCRIPTION SYSTEM REQUIREMENTS

Version: 1.0

System Type:

Subscription Based Education Payment System


---

# 1. PURPOSE


Payment System platformaning pullik xizmatlarini boshqaradi.


Asosiy model:


Student

↓

Subscription

↓

Payment

↓

Access To Learning Content



---

# 2. BUSINESS MODEL


Platforma subscription modeli asosida ishlaydi.


Default:


Monthly Subscription


Price:


50 000 UZS / month



Future support:


Weekly plan


Yearly plan


Premium plan


School plan



---

# 3. SUBSCRIPTION FLOW


Student:


Register


↓

Choose Plan


↓

Make Payment


↓

Payment Verification


↓

Subscription Activated


↓

Access Granted



---

# 4. SUBSCRIPTION MODEL


Database Model:


Subscription



Fields:


id


student


plan


start_date


end_date


status


auto_renew


created_at


updated_at



---

# 5. SUBSCRIPTION STATUS


Available statuses:


ACTIVE


EXPIRED


PENDING


CANCELLED


SUSPENDED



---

# 6. ACCESS CONTROL


Active subscription:


Student can:


View courses


Watch lessons


Take exams


Earn XP


Join leaderboard



---

Expired subscription:


Student cannot:


Open paid lessons


Take paid exams



Student can:


Renew subscription



---

# 7. PAYMENT MODEL


Database Model:


Payment



Fields:


id


user


subscription


amount


currency


payment_method


transaction_id


status


payment_date


created_at



---

# 8. PAYMENT STATUS


Statuses:


PENDING


SUCCESS


FAILED


REFUNDED


CANCELLED



---

# 9. PAYMENT METHODS


Architecture must support:


## Uzbekistan providers:


Click


Payme


Uzcard


Humo



Future:


Stripe


PayPal


International payments



---

# 10. PAYMENT PROCESS


Example:


Student clicks:


"Subscribe"



↓

System creates payment request



↓

Payment provider opens



↓

Student pays



↓

Provider sends callback



↓

System verifies transaction



↓

Subscription activates



---

# 11. PAYMENT SECURITY


Must implement:


Transaction verification


Signature checking


Duplicate payment protection


Secure callbacks


Payment logs



---

# 12. SUBSCRIPTION PLANS


Database Model:


SubscriptionPlan



Fields:


name


price


duration_days


description


features


is_active



Example:


Monthly


50 000 UZS


30 days



---

# 13. FUTURE PLAN SUPPORT


Example:


Free Plan


Basic Plan


Premium Plan


School Plan



---

# 14. AUTO EXPIRATION SYSTEM


Background task checks:


Every day:


Find expired subscriptions


Change status:


ACTIVE

↓

EXPIRED



---

# 15. REMINDER SYSTEM


Before expiration:


7 days before


3 days before


1 day before



Send:


Notification


Email


Telegram Bot (future)



---

# 16. PAYMENT HISTORY


Student can view:


Date


Amount


Plan


Status


Transaction ID



---

# 17. ADMIN PAYMENT PANEL


Admin can see:


All payments


Revenue


Active subscriptions


Expired subscriptions



---

# 18. SUPER ADMIN PAYMENT SETTINGS


Only Super Admin can change:


Subscription price


Payment providers


Currency


Payment rules



---

# 19. MANUAL PAYMENT MANAGEMENT


Admin can:


Activate subscription manually


Extend subscription


Cancel subscription



Every action must create:


Audit Log



---

# 20. REFUND SYSTEM


Future support:


Refund request


Approval


Payment reversal


Refund history



---

# 21. INVOICE SYSTEM


Future feature:


Generate:


Payment receipt


Invoice


Transaction document



---

# 22. PAYMENT ANALYTICS


Dashboard:


Monthly revenue


Daily revenue


Subscription growth


Active users


Churn rate



---

# 23. SECURITY RULES


Important:


Students cannot modify payment status.


Teachers cannot access payment data.


Observers only view allowed statistics.


Only authorized admins can manage payments.



---

# 24. DATABASE RELATIONS


User


↓

Subscription


↓

Payment


↓

Transaction



---

# 25. FUTURE INTEGRATIONS


Support:


Telegram Bot


Mobile App


AI Reminder System


CRM


Accounting System



---

# 26. FINAL PAYMENT PRINCIPLE


Payment system must be:


Secure


Transparent


Reliable


Scalable



The system must handle thousands of students without architecture changes.