---
title: English Translation Style Guide
version: 0.1
status: Draft
owner: Translation Lead
last_updated: 2025-11-05
sources_of_truth:
  - docs/translation/glossary-jp-en.md
  - docs/EN-Translation-Plan.md
  - docs/CD-01_glossary.md
---

## 1. Purpose and Scope

- This guide defines rules for producing high-quality English translations of the JP Primary Document (PD) and Controlled Documents (CD-02–CD-10).
- It ensures consistency in terminology, structure, legal/normative language, links, and formatting across all English Markdown deliverables (`*-en.md`).

## 2. Principles

- English (US) only. Avoid British spellings.
- Preserve the structure and numbering of the Japanese originals (headings, tables, figure numbers).
- Prioritize meaning fidelity over literal phrasing. Keep legal and normative nuance intact.
- Prefer clear, concise, and formal register suitable for specifications and policies.
- Avoid creative rewriting; align with the glossary and established standards.

## 3. Normative Language (RFC 2119/8174)

- Use uppercase MUST, MUST NOT, SHOULD, SHOULD NOT, MAY where normative intent exists. Do not use “shall”.
- Avoid soft terms for requirements (e.g., “try to”, “might need to”).
- If the JP source is non-normative but strong, prefer “SHOULD/RECOMMENDED” rather than “MUST”.
- Example:
  - Correct: “The Operator MUST retain audit logs for at least 365 days.”
  - Avoid: “The Operator shall retain …” or “The Operator needs to retain …”.

## 4. Terminology and the Glossary

- Primary reference: `docs/CD-01_glossary.md` (authoritative definitions and preferred English terms).
- Bilingual mapping: `docs/translation/glossary-jp-en.md` (JP→EN correspondence). Keep it synchronized with `CD-01_glossary.md`.
- Conflict resolution: if a conflict is found, `CD-01_glossary.md` governs definitions; update both files via PR to align usage and rendering.
- Always use the glossary forms; do not introduce new terms without updating the glossary first.
- Introduce abbreviations on first use: “Decentralized Identifier (DID)” then DID thereafter.
- Proper nouns, standards, and product names remain as official English names. Do not translate trademarks.
- If a JP term has potential ambiguity in English, on first occurrence: English term (Japanese term). Example: “trust framework (信頼枠組み)”. Subsequent occurrences: English only.
- When a suitable English term is undecided, add the term to the glossary and resolve before publishing.

## 5. Structure and Headings

- Mirror the original headings and their numbering exactly. Do not consolidate or split sections.
- Keep anchor slugs stable; if adding anchors, use lowercase-hyphenated English.
- Titles/headings: sentence case unless the original clearly implies title case for proper names.

## 6. Lists, Tables, and Examples

- Lists:
  - Use parallel grammatical structure within a list.
  - Use the Oxford comma.
  - End a bullet with a period only if it forms a complete sentence. For fragments, omit the period.
- Tables:
  - Provide a header row. Keep concise, unambiguous column names.
  - Avoid line breaks in cells when possible; split content into separate rows if needed.
  - Keep units and formats consistent across rows.
- Examples and code blocks: Use fenced code blocks; annotate language where relevant.

## 7. Punctuation and Mechanics

- Use ASCII punctuation and half-width characters for English text.
- Use en dashes (–) for ranges (e.g., 5–7 days). Avoid em dashes unless needed for clarity.
- Use “e.g.,” and “i.e.,” with a trailing comma in running text.
- Hyphenation: hyphenate only when needed for clarity (policy-compliant process). Avoid gratuitous hyphenation.

## 8. Numbers, Dates, Units

- Use Arabic numerals. Thousand separators with commas for non-identifiers (e.g., 10,000). No separators for identifiers or codes.
- Dates: ISO 8601 (YYYY-MM-DD). Times: 24-hour format with time zone where relevant (prefer UTC).
- Units: Use SI symbols with a space between the number and unit (e.g., 20 ms, 10 MB). Do not pluralize symbols.
- Currency: ISO code prefix (e.g., USD 1,000). Avoid local currency symbols unless essential.

## 9. Legal and Compliance Phrasing

- Prefer precise, testable language. Avoid ambiguous verbs like “handle”, “address” without specifics.
- Replace “shall”/“shall not” with MUST/MUST NOT. Use SHOULD/SHOULD NOT for recommendations.
- When referencing laws and standards, cite official English titles and editions/dates in text; link to stable official URLs where available.

## 10. Links and Cross-Referencing

- In the repository: JP↔EN cross-links are permitted to aid development.
- For release packages: links must be language-internal only (EN→EN). Remove or adjust any JP links.
- Use relative links within the same language. Avoid linking to `review/`, `plan/`, `revised/`, `samples/`, `pdfdocs/` in deliverables.

## 11. File and Path Conventions

- Place English files alongside JP originals with the suffix `-en.md`.
- Keep file names aligned with originals; do not translate file names beyond adding `-en`.
- Use backticks for filenames, directories, and inline code-like terms (e.g., `docs/cd/...`).

## 12. Handling JP-Specific Concepts

- Cultural or legal concepts without direct English equivalents:
  - Prefer a widely accepted English term; if none exists, provide an explanatory paraphrase on first occurrence and optionally include the JP term in parentheses.
  - Keep subsequent uses in English only, unless clarity requires the JP term again.

## 13. Placeholders and Draft Markers

- Allowed placeholders: `[TBD]` only in the explicitly permitted PD fields (PD §4 contacts/IDs and PD §13 DID URL) per plan.
- Remove all other draft markers (Draft/WIP/ToDo/FIXME) from deliverables.

## 14. Tone, Voice, and Person

- Prefer active voice for requirements and responsibilities: “The Operator MUST …”.
- Use third person. Avoid “we/you” unless quoting policy text.
- Keep a formal, neutral tone. Avoid marketing language.

## 15. Review Checklist (EN QA)

- Terminology matches `glossary-jp-en.md` throughout.
- Normative keywords follow RFC 2119/8174 (MUST/SHOULD/MAY), no “shall”.
- Headings/numbering mirror JP originals.
- Lists/tables are formatted and consistent; punctuation rules applied.
- Dates/units/currency follow this guide.
- Links are valid and language-internal for release outputs.
- No internal-only references (review/plan/revised/samples/pdfdocs) in deliverables.
- No stray draft markers; placeholders only where permitted.
- Frontmatter metadata (title, version, date) is updated.

## 16. Examples

Example list with Oxford comma and mixed fragment/sentence rules:

```
The audit logs MUST include:
- timestamp (UTC)
- subject identifier (DID)
- action type, scope, and result
- A human-readable reason, if applicable.
```

Example normative phrasing:

```
The Operator MUST implement access controls consistent with ISO/IEC 27001. Controls SHOULD be reviewed at least annually. Emergency access MAY be granted under documented break-glass procedures.
```

## 17. Governance and Changes

- Owner: Translation Lead. Propose changes via PRs referencing concrete examples.
- All changes must be reflected in `glossary-jp-en.md` where terminology is affected.
- Update `last_updated` on substantive modifications.


