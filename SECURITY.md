# Security Audit — Student Dashboard App

## Finding 1: Secret key exposed in settings.py

*Risk:* Anyone with access to the source code could forge sessions and cookies.

*Fix:* Moved SECRET_KEY into environment variables using os.environ.get().

*Location:* project/settings.py


## Finding 2: Missing production security settings

*Risk:* DEBUG mode can expose stack traces and sensitive information.

*Fix:* Added DEBUG environment variable logic and HTTPS-related security settings.

*Location:* project/settings.py


## Finding 3: Risk of CSRF attacks on forms

*Risk:* Another website could submit forms on behalf of a logged-in user.

*Fix:* Verified that every POST form contains {% csrf_token %}.

*Location:* templates/grades/add.html


## Finding 4: Potential SQL injection risk

*Risk:* Raw SQL string concatenation could allow attackers to manipulate queries.

*Fix:* Django ORM is used instead of raw SQL, which automatically uses parameterized queries.

*Location:* grades/views.py


## Finding 5: Potential XSS vulnerability

*Risk:* Using |safe on user-generated content could execute malicious JavaScript.

*Fix:* Verified templates use Django auto-escaping with {{ variable }} and do not use |safe.

*Location:* templates/grades/
