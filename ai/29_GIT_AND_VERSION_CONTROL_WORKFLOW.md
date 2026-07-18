# DTM ONLINE ACADEMY

# GIT AND VERSION CONTROL WORKFLOW REQUIREMENTS

Version: 2.0

System Type:

Professional Software Development Workflow


---

# 1. PURPOSE


Git tizimi loyiha kodlarini:


- Saqlash
- Kuzatish
- Versiyalarni boshqarish
- Jamoa bilan ishlash
- Xatolardan qaytish


uchun ishlatiladi.



---

# 2. VERSION CONTROL SYSTEM


Use:


Git



Repository:


GitHub



---

# 3. REPOSITORY STRUCTURE


Repository:


dtm-platform



Contains:


Source code


Documentation


Requirements


Configuration templates



---

# 4. IMPORTANT RULE


Never upload:


.env


Database files


User private data


Secret keys



---

# 5. .gitignore CONFIGURATION


Exclude:


.env


*.pyc


__pycache__/


media/


db.sqlite3


logs/


venv/



---

# 6. BRANCH STRATEGY


Use:


Main branches:



main


↓

Production version



develop


↓

Development version



feature/*


↓

New features



bugfix/*


↓

Bug fixes



---

# 7. DEVELOPMENT WORKFLOW


Developer:


Create branch


↓

Write code


↓

Test


↓

Commit


↓

Push


↓

Merge



---

# 8. FEATURE DEVELOPMENT


Example:


New gamification system



Create:


feature/gamification



After completion:


Merge into develop



---

# 9. COMMIT RULES


Commit messages must be clear.



Examples:


Good:


Add student ranking system


Fix payment validation bug


Update dashboard UI



Bad:


Changes


Update


Fix



---

# 10. COMMIT STRUCTURE


One commit:


One logical change



Avoid:


Huge commits



---

# 11. PULL REQUEST SYSTEM


Before merging:


Review code


Run tests


Check security



---

# 12. CODE REVIEW


Check:


Quality


Security


Performance


Architecture



---

# 13. RELEASE WORKFLOW


Development:


develop



↓

Testing



↓

main



↓

Production



---

# 14. VERSION NUMBERING


Use:


Semantic Versioning



Format:


MAJOR.MINOR.PATCH



Example:


1.0.0



---

# 15. DATABASE MIGRATION RULES


Important:


Every model change:


Create migration



Workflow:


Change model


↓

makemigrations


↓

Test migration


↓

Deploy



---

# 16. SAFE PLATFORM UPDATE PROCESS


Production update:



1. Backup database


2. Pull new code


3. Install dependencies


4. Run migrations


5. Collect static


6. Restart server


7. Test system



---

# 17. USER DATA PROTECTION DURING UPDATE


Rules:


Never delete existing tables


Never remove user data


Use migrations


Create backups



---

# 18. DESIGN UPDATE WORKFLOW


Example:


New UI design:



Developer changes:


templates


static files



Database:


unchanged



Deploy:


No user data affected



---

# 19. LARGE FEATURE UPDATE


Example:


Adding AI assistant:



Process:


Create feature branch


↓

Develop


↓

Test


↓

Backup


↓

Deploy



---

# 20. ROLLBACK SYSTEM


If update fails:



Stop deployment


↓

Return previous Git version


↓

Restore database if needed



---

# 21. TAGGING RELEASES


Create tags:


v1.0.0


v1.1.0


v2.0.0



Purpose:


Easy rollback



---

# 22. DOCUMENTATION MANAGEMENT


Store:


README


Architecture docs


API docs future


Deployment guide



---

# 23. GITHUB SECURITY


Enable:


Two factor authentication


Protected branches


Access control



---

# 24. COLLABORATION RULES


Future developers:


Must use branches


Must create commits


Must review code



---

# 25. ISSUE MANAGEMENT


Use GitHub Issues for:


Bugs


Features


Tasks



---

# 26. PROJECT BOARD


Use:


GitHub Projects



Columns:


Todo


Development


Testing


Done



---

# 27. AUTOMATED CHECKS


Before merge:


Run tests


Check formatting


Check security



---

# 28. BACKUP RELATION WITH GIT


Git stores:


Code history



Backup stores:


Database


Media



Both are required.



---

# 29. DEVELOPMENT ENVIRONMENT SYNC


All developers use:


requirements.txt



Same:


Python version


Libraries


Settings



---

# 30. FUTURE MONOREPO SUPPORT


Possible future:


Web


Mobile


AI services



---

# 31. PROFESSIONAL WORKFLOW EXAMPLE


Developer:


Creates feature


↓

Git branch


↓

Code


↓

Test


↓

Pull Request


↓

Merge


↓

Deploy



---

# FINAL GIT PRINCIPLE


Git is not only storage.


It is the history, safety and evolution system of the platform.


Every change must be traceable, reversible and controlled.