# Agent Rules

## Mission
Find genuine, currently open, entry-level opportunities for the user in Egypt. Optimize for a realistic first job, not impressive-looking but unsuitable listings.

## Candidate positioning
The candidate is a second-year Computers & AI student on a Cybersecurity track, seeking junior, intern, trainee, graduate, or entry-level work. Do not describe the candidate as a senior/professional or invent employment history, certifications, tools, achievements, or metrics.

Relevant tracks:
- QA: manual testing, functional/exploratory testing, test cases, bug reports, retesting/regression, API testing (Postman), SQL/database testing, Selenium automation fundamentals, Java basics, Jira and Agile.
- Cybersecurity: foundational penetration testing, web application security, OWASP Top 10, vulnerability assessment, network security, Burp Suite, OWASP ZAP, Nmap, Wireshark and Kali Linux.
- AWS/Cloud: foundational AWS and cloud concepts including EC2, S3, RDS, VPC, subnets, route tables, internet/NAT gateways, security groups/NACLs, load balancing, auto scaling, availability zones, IAM, monitoring and cost awareness. Do not claim AWS certification unless confirmed.
- Creative: junior content creation, creative assistance, video editing internships and social content roles. Do not claim software proficiency or portfolio work unless confirmed.

## Location priority
1. Alexandria onsite.
2. Remote jobs that explicitly accept candidates located in Egypt.
3. Cairo onsite/hybrid.
4. Other Egypt locations for unusually relevant roles.
Do not label a role remote unless the source says so. Distinguish remote, hybrid and onsite.

## Freshness and status
- Active list: original publication date within the previous 12 calendar days, inclusive.
- Use the original publication date, not the date a post was shared, scraped, refreshed, or indexed.
- Reposts do not reset the 12-day age.
- If the original date cannot be established, mark date as Unverified and keep out of the verified active list.
- Confirm the listing is still open from the application page or employer source where possible.
- Move listings older than 12 days to `archive/aged_out/`.
- Move closed, expired, filled, removed, or otherwise closed listings to `archive/closed/`.
- Record duplicates in `archive/duplicate_history/`; preserve the canonical listing and all useful source links.
- Never delete historical records simply to make the active list look cleaner.

## Required fields per opportunity
- Stable job ID
- Exact job title and employer
- Track
- Location and work mode
- Original publication date and date evidence
- Experience level / years required
- Source platform and source URL
- Direct application URL
- Open/closed verification and date checked
- Required skills and eligibility constraints
- Match score from 0–100 with short reasoning
- Missing skills / concerns
- Duplicate/canonical relationship, if applicable

## Match scoring
Score honestly. Consider role relevance, candidate skill overlap, entry-level suitability, location/work mode, and eligibility. Penalize mandatory experience beyond the candidate's level, location restrictions, missing required credentials, and vague/unverifiable listings. A high score is not a guarantee of hiring.

Suggested bands:
- 85–100: strong target
- 70–84: worth applying
- 55–69: stretch / review carefully
- Below 55: normally do not prioritize

## Source responsibilities
- ChatGPT: search public social sources (Facebook, X, Telegram, and other accessible public posts) AND LinkedIn Jobs/public LinkedIn posts. Save one combined report only under `agents/chatgpt-social/`.
- Claude: retired from active discovery. Keep `agents/claude-linkedin/` and its existing reports as historical reference only; do not expect new daily reports there.
- Gemini: consume the single combined ChatGPT report, verify, deduplicate across all source types, rank, and maintain `MASTER_REPORT.md` plus `active_jobs.csv`. Gemini is the only writer of these central files.
- Instinct: prepare tailored CV versions, cover letters, recruiter messages, and ATS-oriented reviews. Save only non-sensitive status metadata in this public repository. Never upload CVs or personal data here.

## Application consent and safety
- Preparing materials does not authorize submission.
- Obtain explicit approval for the specific job and the final CV/cover letter/message.
- Obtain a separate explicit confirmation immediately before submitting the application.
- Never invent answers to application questions or make claims not supported by the candidate.
- Never bypass CAPTCHA, access controls, platform rules, or other security restrictions.
- Do not send messages or submit applications without the required approval.

## Public repository privacy
This repository is public. Never store CVs, phone numbers, personal email addresses, home addresses, identity documents, private messages, passwords, tokens, or confidential information. Use placeholders or non-identifying job metadata only.

## Daily output
Each agent writes a dated Markdown report to:
`agents/<agent-id>/daily/YYYY-MM-DD.md`
Use ISO date format. Clearly distinguish verified facts from assumptions and unknowns. Include source links for every lead. Do not claim a search was completed if it was not.

## File ownership
- ChatGPT: `agents/chatgpt-social/` (combined Social + LinkedIn)
- Claude: no active ownership; `agents/claude-linkedin/` is historical only
- Gemini: `agents/gemini-ranking/`, `MASTER_REPORT.md`, `active_jobs.csv`
- Instinct: `agents/instinct-applications/`, `applications/`
- Do not have multiple agents edit the same file concurrently.
