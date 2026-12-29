# MAMA BRIDGE – Database Design

## 1. Introduction

This document describes the proposed database structure for MAMA BRIDGE. The system will use PostgreSQL as its relational database.

The database will store information about users, their profiles, opportunities, organisations, resources, and applications.

The design will prioritise data integrity, privacy, security, and future scalability.

## 2. Database Design Principles

The database will follow these principles:

- **Data integrity:** Relationships between records must remain consistent.
- **Privacy:** Collect only information necessary for the platform to function.
- **Security:** Protect user credentials and personal information.
- **Scalability:** Allow the platform to support additional countries and communities.
- **Maintainability:** Use clear table names and relationships.
- **Reliability:** Keep opportunity information linked to identifiable sources.

## 3. Proposed Database Tables

### 3.1 Users

Stores account and authentication information.

| Field | Description |
|---|---|
| user_id | Unique user identifier (Primary Key) |
| full_name | User's name |
| email | Unique email address |
| password_hash | Securely hashed password |
| role | User role, such as user or administrator |
| created_at | Account creation date |
| updated_at | Last account update |

### 3.2 Mother Profiles

Stores information that helps personalise opportunities and guidance.

| Field | Description |
|---|---|
| profile_id | Unique profile identifier (Primary Key) |
| user_id | References Users |
| country_id | References Countries |
| education_level | Highest education level |
| skills | Skills and abilities |
| interests | Areas of interest |
| career_goals | User's career aspirations |
| preferred_language | Preferred communication language |

### 3.3 Countries

Stores countries supported by the platform.

| Field | Description |
|---|---|
| country_id | Unique country identifier (Primary Key) |
| country_name | Country name |
| country_code | Country code |

Initial countries: Uganda and Ghana.

### 3.4 Opportunities

Stores educational, employment, entrepreneurship, and financial opportunities.

| Field | Description |
|---|---|
| opportunity_id | Unique opportunity identifier (Primary Key) |
| title | Opportunity title |
| description | Opportunity description |
| category | Education, employment, entrepreneurship, or funding |
| country_id | Relevant country |
| location | Opportunity location or remote status |
| eligibility | Eligibility criteria |
| application_procedure | How to apply |
| deadline | Application deadline, if applicable |
| status | Active, expired, unverified, or archived |
| last_verified_at | Date information was last checked |
| created_at | Record creation date |

### 3.5 Organisations

Stores information about organisations providing opportunities and services.

| Field | Description |
|---|---|
| organisation_id | Unique organisation identifier (Primary Key) |
| name | Organisation name |
| description | Organisation background |
| website | Official website |
| contact_email | Public contact email |
| country_id | Country of operation |

### 3.6 Sources

Stores the original sources used to verify platform information.

| Field | Description |
|---|---|
| source_id | Unique source identifier (Primary Key) |
| source_name | Name of the source |
| source_url | Original source link |
| source_type | Official website, institution, or other source |
| last_checked_at | Last verification date |

### 3.7 Resources

Stores useful support information, including educational materials and links to relevant services.

| Field | Description |
|---|---|
| resource_id | Unique resource identifier (Primary Key) |
| title | Resource title |
| description | Resource description |
| category | Resource category |
| country_id | Relevant country |
| source_id | References Sources |
| status | Current verification status |
| created_at | Record creation date |

### 3.8 Saved Opportunities

Tracks opportunities saved by users.

| Field | Description |
|---|---|
| saved_id | Unique identifier (Primary Key) |
| user_id | References Users |
| opportunity_id | References Opportunities |
| saved_at | Date saved |

### 3.9 Applications

Allows users to track opportunities they intend to apply for or have applied to.

| Field | Description |
|---|---|
| application_id | Unique identifier (Primary Key) |
| user_id | References Users |
| opportunity_id | References Opportunities |
| application_status | Interested, preparing, submitted, or completed |
| notes | Optional private notes |
| created_at | Record creation date |
| updated_at | Last update date |

## 4. Relationships Between Tables

The proposed relationships include:

- One user can have one mother profile.
- One country can have many user profiles.
- One country can have many opportunities.
- One organisation can provide many opportunities.
- One user can save many opportunities.
- One opportunity can be saved by many users.
- One user can track many applications.
- One opportunity can be associated with many applications.
- One source can support multiple resources and opportunities.

## 5. Database Security and Privacy

The database will follow these security practices:

- Passwords will never be stored as plain text.
- Passwords will be stored using secure password hashing.
- Users will only access information they are authorised to view.
- Personal information will be collected only when necessary.
- Private application notes will not be visible to other users.
- Sensitive personal details will not be required for basic opportunity matching.
- Additional privacy and safeguarding measures will be considered for users under 18.

## 6. Opportunity Verification

Every opportunity should be traceable to its original source.

The platform should retain:

- The original source URL.
- The date the information was last checked.
- Eligibility requirements.
- Application instructions.
- Application deadline, where applicable.
- Verification status.

Unverified or expired opportunities should not be presented as confirmed active opportunities.

## 7. Future Database Improvements

As the platform develops, the database may include:

- Community information.
- Additional African countries.
- Multilingual content.
- AI recommendation history.
- User feedback.
- Opportunity application documents.
- Organisation verification records.

These features will be introduced only when required and when appropriate privacy safeguards are in place.

## 8. Conclusion

This database design provides an initial foundation for MAMA BRIDGE. It will evolve as the platform's requirements become clearer and the development process progresses.
