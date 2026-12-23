# Abhimo Voice AI — Company Knowledge Base

Structured, verified, and maintainable company knowledge base for **Abhimo Technologies Private Limited, Mangaluru**. Designed to be validated deterministically in Phase 2 and indexed for retrieval-augmented generation (RAG) in a later phase.

## Structure

```text
knowledge_base/
├── company/
│   ├── overview.md         # Company background, mission, vision, leadership, listed clients
│   ├── products.md         # Published software suite (FAMS, ITAM, DMS, etc.) & gaps
│   ├── services.md         # Services, 24/7 support, data management, internships
│   ├── industries.md       # Banking, Oil & Gas, Cashew, Education, and other sectors
│   ├── contact.md          # Official contact details, social links, enquiry process
│   └── support.md          # Support channels, availability, and unverified SLA gaps
├── faqs/
│   └── faqs.json           # 40 phone-friendly customer FAQs with verification status
├── policies/
│   └── assistant_policy.md # AI receptionist behavior, safety, privacy, and honesty rules
├── metadata/
│   ├── sources.json        # Official source URLs, retrieval dates, and access statuses
│   └── missing_information.json # Unverified items requiring company confirmation
└── README.md
```

## Sourcing & Accuracy Standards

- All `verified` facts come directly from publicly accessible official pages on `https://www.abhimo.com/` retrieved on **2026-12-22**.
- Restricted third-party pages (such as LinkedIn) are documented honestly in `metadata/sources.json` without scraping restricted content.
- Missing details (pricing, exact street address, office hours, depreciation methods, banking inventory product naming, SLAs, certifications, etc.) are explicitly tracked in `metadata/missing_information.json` and marked `unverified` in `faqs/faqs.json`.
- No internal routes, personal employee emails, or fabricated claims are stored here.

## Updating the Knowledge Base

1. Update the relevant Markdown or JSON file while preserving factual accuracy.
2. Add or update source entries in `metadata/sources.json` with the URL and retrieval date (`YYYY-MM-DD`).
3. Move resolved items out of `metadata/missing_information.json` once confirmed directly by Abhimo Technologies.
4. Keep every FAQ item unique (`id` and normalized `question`) with valid `verification_status` (`verified` or `unverified`).
5. Run the backend validation service (`GET /api/v1/knowledge/status` or the loader module) to verify integrity.
