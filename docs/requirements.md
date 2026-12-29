# MAMA BRIDGE — System Requirements

## 1. Introduction

This document defines the functional and non-functional requirements for MAMA BRIDGE.

MAMA BRIDGE is a multilingual, AI-assisted digital platform designed to empower young mothers in Indigenous and local communities through access to education, employment, skills development, entrepreneurship and support services.

The initial geographical focus is Uganda and Ghana, with a long-term ambition to expand across Africa.

## 2. Target Users

The primary users are young mothers in Indigenous and local communities.

The platform will serve young mothers who:
- Want to continue or return to education.
- Are seeking employment or internships.
- Want to acquire new skills.
- Are interested in entrepreneurship.
- Need access to relevant support services.
- Have difficulty finding reliable information about available opportunities.

Other system users will include:
- Platform administrators.
- Opportunity and resource verifiers.
- Relevant partner organisations (in future versions).

## 3. Functional Requirements

Functional requirements describe what the system must do.

### 3.1 User Management
- FR-01: Users should be able to create accounts.
- FR-02: Users should be able to log in and log out securely.
- FR-03: Users should be able to manage their profiles.
- FR-04: Users should be able to update their personal information.
- FR-05: The system should support different user roles and permissions.
- FR-06: Users should be able to control their privacy and consent preferences.

### 3.2 User Profiles and Goals
- FR-07: Users should be able to provide information about their education, skills and experience.
- FR-08: Users should be able to identify their interests and career aspirations.
- FR-09: Users should be able to indicate the types of opportunities they are interested in.
- FR-10: Users should be able to select their country and relevant location.
- FR-11: Users should be able to update their goals as their circumstances change.

### 3.3 Opportunity Management
- FR-12: The platform should provide access to employment opportunities.
- FR-13: The platform should provide access to scholarships and educational opportunities.
- FR-14: The platform should provide access to internships and vocational training.
- FR-15: The platform should provide access to entrepreneurship and funding opportunities.
- FR-16: Users should be able to search and filter opportunities.
- FR-17: Each opportunity should display relevant eligibility criteria, requirements and application procedures.
- FR-18: Opportunities should include original information sources and application links where available.
- FR-19: The system should identify expired, unverified and active opportunities accurately.

### 3.4 Opportunity Matching
- FR-20: The system should recommend opportunities based on users' interests, skills, education and goals.
- FR-21: The system should explain why an opportunity is recommended.
- FR-22: The system should identify qualifications or skills users may still need.
- FR-23: The system should provide guidance on documents and requirements for applications.
- FR-24: Users should be able to save opportunities for future reference.

### 3.5 Application Tracking
- FR-25: Users should be able to record opportunities they intend to apply for.
- FR-26: Users should be able to update their application progress.
- FR-27: Users should be able to view their saved opportunities and tracked applications.

### 3.6 Support Services and Resources
- FR-28: Users should be able to discover relevant support organisations and services.
- FR-29: The platform should provide information about relevant maternal, family, childcare and community resources.
- FR-30: Resources should include their provider and relevant contact or access information.

### 3.7 AI-Powered Guidance
- FR-31: Users should be able to interact with an AI-assisted guidance system.
- FR-32: The AI should help users understand their goals and identify relevant opportunities.
- FR-33: The AI should explain opportunity requirements using reliable information sources.
- FR-34: The AI should suggest practical pathways for users who do not currently meet opportunity requirements.
- FR-35: The AI should communicate uncertainty when reliable information is unavailable.
- FR-36: The platform should progressively support relevant local languages.

### 3.8 Administration and Verification
- FR-37: Authorised administrators should be able to add opportunities and resources.
- FR-38: Administrators should be able to update and remove outdated information.
- FR-39: Authorised reviewers should be able to verify information sources.
- FR-40: The system should record verification dates and statuses.

## 4. Non-Functional Requirements

Non-functional requirements describe how the platform should operate.

### 4.1 Security
- NFR-01: User passwords must be securely hashed.
- NFR-02: Access to protected resources must require appropriate authorisation.
- NFR-03: Sensitive configuration and API keys must not be exposed.
- NFR-04: The platform must validate user input.
- NFR-05: Personal information must be protected against unauthorised access.

### 4.2 Privacy and Safeguarding
- NFR-06: The platform should collect only information necessary for its services.
- NFR-07: Users should understand why their information is collected.
- NFR-08: Sensitive personal disclosures should not be compulsory.
- NFR-09: Appropriate safeguards must be established for users under 18.
- NFR-10: Community knowledge must only be published with appropriate permission.

### 4.3 Accessibility and Usability
- NFR-11: The platform should have a simple and intuitive interface.
- NFR-12: The platform should work on mobile devices, tablets and computers.
- NFR-13: The platform should accommodate users with different levels of digital literacy.
- NFR-14: The platform should be designed for low-bandwidth environments.
- NFR-15: The platform should progressively support local languages.

### 4.4 Reliability
- NFR-16: Opportunity information should be traceable to its original source.
- NFR-17: Outdated information should be identified and clearly labelled.
- NFR-18: AI recommendations should be based on available and relevant information.
- NFR-19: The platform should communicate when information cannot be verified.

### 4.5 Maintainability and Scalability
- NFR-20: The system should use a modular architecture.
- NFR-21: The codebase should be documented and maintainable.
- NFR-22: The architecture should accommodate additional African countries.
- NFR-23: The system should support future integration with external organisations and services.

## 5. Initial Development Priorities

The development team will prioritise:

1. User registration and authentication.
2. User profiles and goal management.
3. Country and location management.
4. Opportunity and resource management.
5. Administrative verification.
6. Opportunity search and filtering.
7. Personalised opportunity matching.
8. Application tracking.
9. AI-assisted guidance.
10. Multilingual accessibility.

## 6. Out of Scope for the Initial Version

- Guaranteeing employment or scholarship placements.
- Directly providing financial assistance.
- Automatically submitting applications for users.
- Replacing professional medical, legal or financial services.
- Immediate expansion to every African country.
- Publishing sensitive community information without appropriate permission.

## 7. Future Considerations

Future versions may introduce:
- Voice-based AI interaction.
- Additional African languages.
- Mentorship connections.
- Partnerships with employers and educational institutions.
- More advanced recommendation systems.
- Expansion into additional African countries.

## 8. Conclusion

These requirements provide an initial foundation for the design and development of MAMA BRIDGE.

They will be reviewed and refined through discussions with young mothers, community representatives and relevant organisations in Uganda and Ghana.
