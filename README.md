# MahiLingo

MahiLingo is a German language-learning application built with Python and Flask.

The project follows a maintainable, enterprise-style architecture. It is being developed step by step to practise clean code, domain modelling, automated testing, and professional software design.

## Current Features

- Flask application factory
- Development, testing, and production configurations
- German-to-English vocabulary domain model
- Validation using custom domain exceptions
- Automated unit tests with pytest
- SQLite database integration foundation
- Secure Git configuration for excluding API keys and local files

## Architecture

MahiLingo is designed as a layered modular monolith:

- **Domain:** Core vocabulary models, rules, and exceptions
- **Repositories:** Interfaces and implementations for data storage
- **Services:** Application use cases and business operations
- **Web:** Flask routes, API endpoints, and request handling
- **Templates and Static Files:** User interface, styling, and browser behaviour
- **Tests:** Automated unit and integration tests
