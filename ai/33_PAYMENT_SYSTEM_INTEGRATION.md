# DTM ONLINE ACADEMY

# PAYMENT SYSTEM INTEGRATION REQUIREMENTS

Version: 2.0

System Type:

Subscription Based Educational Payment System


---

# 1. PURPOSE


Payment System platformada pullik ta'lim xizmatlarini boshqaradi.


Asosiy vazifalar:


- Obuna sotish
- To‘lovlarni qabul qilish
- Obuna muddatini nazorat qilish
- To‘lov tarixini saqlash
- Moliyaviy hisobot yaratish



---

# 2. BUSINESS MODEL


Platforma:


Subscription Model



Example:


Monthly subscription:


50 000 UZS / month



Access:


All DTM courses



---

# 3. PAYMENT FLOW


Student:


Chooses subscription


↓

Payment page


↓

Payment provider


↓

Payment confirmation


↓

Subscription activated


↓

Course access enabled



---

# 4. PAYMENT PROVIDER INTEGRATION


Support:


Local payment systems



Examples:


Click


Payme


Uzum Bank


Apelsin



Future:


International payments



---

# 5. PAYMENT ARCHITECTURE


Flow:


Frontend


↓

Backend


↓

Payment API


↓

Payment provider


↓

Callback


↓

Database update



---

# 6. PAYMENT MODEL


Database entity:


Payment



Fields:


User


Amount


Transaction ID


Provider


Status


Created date


Completed date



---

# 7. PAYMENT STATUS


Statuses:


PENDING


SUCCESS


FAILED


CANCELLED


REFUNDED



---

# 8. SUBSCRIPTION MODEL


Database entity:


Subscription



Fields:


User


Plan


Start date


End date


Status



---

# 9. SUBSCRIPTION PLANS


Future support:


Monthly


Quarterly


Yearly


Premium



---

# 10. ACCESS CONTROL LOGIC


When student opens course:



Check subscription



IF active:


Allow access



ELSE:


Show subscription page



---

# 11. PAYMENT SECURITY


Rules:


Never store card information


Validate transactions


Verify callbacks



---

# 12. CALLBACK VERIFICATION


After payment:


Provider sends callback



System checks:


Transaction ID


Amount


User


Status



---

# 13. DUPLICATE PAYMENT PROTECTION


Prevent:


Double activation


Repeated transactions



Use:


Unique transaction ID



---

# 14. PAYMENT HISTORY


Student can view:


Date


Amount


Status


Subscription period



---

# 15. ADMIN PAYMENT PANEL


Admin sees:


All transactions


Revenue


Active subscriptions


Failed payments



---

# 16. SUPER ADMIN PAYMENT CONTROL


Only Super Admin:


Change payment settings


Manage providers


Change financial configuration



---

# 17. REVENUE DASHBOARD


Display:


Daily income


Monthly income


Yearly income


Active users


Subscription growth



---

# 18. FINANCIAL REPORTS


Generate:


Payment report


Revenue report


User subscription report



Export:


PDF


Excel


CSV



---

# 19. REFUND SYSTEM


Future feature:


Admin request


Payment provider confirmation


Subscription update



---

# 20. DISCOUNT SYSTEM


Future:


Promo codes


Coupons


Student discounts



---

# 21. FREE ACCESS SYSTEM


Support:


Trial period


Free lessons


Scholarship accounts



---

# 22. PAYMENT NOTIFICATIONS


Send:


Payment successful


Subscription expiring


Subscription expired



---

# 23. EXPIRATION MANAGEMENT


System automatically:


Checks dates


Blocks expired access


Sends reminders



---

# 24. AUTOMATIC REMINDER SYSTEM


Examples:


7 days before expiration


1 day before expiration


Expired notification



---

# 25. PAYMENT ERROR HANDLING


If failed:


Save error


Notify user


Allow retry



---

# 26. TRANSACTION LOGGING


Record:


User


Time


Amount


Provider response


Status



---

# 27. DATABASE SECURITY


Protect:


Payment records


Transaction data


Financial information



---

# 28. TEST PAYMENT ENVIRONMENT


Before production:


Use sandbox mode



Test:


Success payment


Failed payment


Cancelled payment



---

# 29. PAYMENT INTEGRATION TESTING


Check:


Callback


Subscription activation


Access control



---

# 30. COMMISSION MANAGEMENT


Future:


Teacher revenue sharing


Partner commissions



---

# 31. MULTI-CURRENCY SUPPORT


Future:


UZS


USD


EUR



---

# 32. PAYMENT ANALYTICS


Analyze:


Conversion rate


Revenue growth


Subscription retention



---

# 33. BUSINESS INTELLIGENCE


Future:


Predict revenue


Analyze user behavior


Recommend pricing



---

# 34. AI PAYMENT ASSISTANT


Future:


Detect failed payments


Predict subscription cancellation


Suggest offers



---

# FINAL PAYMENT PRINCIPLE


Payment system must be:


Secure


Transparent


Reliable


Easy for students


Easy to manage


The platform revenue model depends on a stable payment system.