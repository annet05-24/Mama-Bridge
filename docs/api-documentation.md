# MAMA BRIDGE – API Documentation

## 1. Introduction

This document describes the proposed API structure for MAMA BRIDGE.

The API will allow the frontend application to communicate with the backend, retrieve information, submit user data, and access platform services.

The backend is planned to use Python FastAPI.

## 2. API Design

The API will follow REST architectural principles.

**Base URL (development):**

`http://localhost:8000/api/v1`

All endpoints will use JSON for request and response data unless otherwise specified.

## 3. Authentication Endpoints

These endpoints will manage user registration and login.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate a user |
| POST | `/auth/refresh` | Refresh an access token |
| POST | `/auth/logout` | Log out a user |

Authentication will use secure token-based authentication.

## 4. User Profile Endpoints

These endpoints will allow users to manage their profiles.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/users/me` | Retrieve the current user's account |
| PUT | `/users/me` | Update account information |
| GET | `/profiles/me` | Retrieve the current user's profile |
| PUT | `/profiles/me` | Update profile information |

## 5. Country Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/countries` | Retrieve supported countries |
| GET | `/countries/{country_id}` | Retrieve a specific country |

## 6. Opportunity Endpoints

These endpoints will allow users to discover and interact with opportunities.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/opportunities` | Retrieve available opportunities |
| GET | `/opportunities/{opportunity_id}` | Retrieve opportunity details |
| GET | `/opportunities/search` | Search for opportunities |
| GET | `/opportunities/recommended` | Retrieve recommended opportunities |
| POST | `/opportunities/{opportunity_id}/save` | Save an opportunity |
| DELETE | `/opportunities/{opportunity_id}/save` | Remove a saved opportunity |

Search and filtering may support:

- Country
- Opportunity category
- Education level
- Skills
- Interests
- Application deadline
- Location or remote availability

## 7. Application Tracking Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/applications` | Create an application tracking record |
| GET | `/applications` | Retrieve the current user's application records |
| GET | `/applications/{application_id}` | Retrieve an application record |
| PUT | `/applications/{application_id}` | Update application status or notes |
| DELETE | `/applications/{application_id}` | Delete an application tracking record |

These records help users organise their applications. They do not submit applications to external organisations.

## 8. Resource Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/resources` | Retrieve available resources |
| GET | `/resources/{resource_id}` | Retrieve resource details |
| GET | `/resources/search` | Search for resources |

Resources may include educational materials, support services, and links to verified organisations.

## 9. AI Guidance Endpoints

The AI component will provide personalised guidance based on a user's goals, interests, skills, and available opportunities.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/guidance/chat` | Send a message and receive AI guidance |
| POST | `/guidance/match` | Find opportunities matching a user's profile |
| POST | `/guidance/skills-gap` | Identify skills or qualifications a user may need |

AI-generated guidance must distinguish verified information from general suggestions. It must not invent opportunities, eligibility requirements, or application deadlines.

## 10. Administration Endpoints

Administrative endpoints will support opportunity and resource management.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/admin/opportunities` | Create an opportunity |
| PUT | `/admin/opportunities/{opportunity_id}` | Update an opportunity |
| DELETE | `/admin/opportunities/{opportunity_id}` | Archive or remove an opportunity |
| POST | `/admin/resources` | Create a resource |
| PUT | `/admin/resources/{resource_id}` | Update a resource |
| GET | `/admin/opportunities/pending` | Retrieve opportunities awaiting verification |

These endpoints will require appropriate administrative permissions.

## 11. Standard HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created successfully |
| 204 | Request successful with no response body |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Permission denied |
| 404 | Resource not found |
| 422 | Request validation failed |
| 500 | Internal server error |

## 12. API Security

The API will implement:

- Secure password hashing.
- Token-based authentication.
- Role-based access control.
- Input validation.
- Protection of private user information.
- Appropriate rate limiting.
- Secure handling of environment variables and API keys.

## 13. Future Improvements

Future API capabilities may include:

- Multilingual AI interactions.
- Voice-based guidance.
- Notifications about relevant opportunities.
- Additional country-specific services.
- Improved recommendation algorithms.

## 14. Conclusion

This document provides the initial API blueprint for MAMA BRIDGE. The endpoints will be refined as the system requirements and implementation details develop.

The API documentation will be updated whenever significant changes are made to the backend.
