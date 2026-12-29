# kali-web-posture-audit

Zero-dependency Python 3 and Bash command-line utilities for quickly checking web security headers, HTTPS transport posture, and search/AI-crawler `robots.txt` directives from a Kali Linux or Linux workstation.

Built and maintained by **[Reza Razm](https://rezarazm.com/)**.

## What It Checks

- **Transport & browser security headers:** `Strict-Transport-Security`, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, and `Content-Security-Policy`.
- **Search & AI crawler policy (`robots.txt`):** Verifies reachability, lists declared XML sitemaps, and checks explicit directives for `Googlebot`, `Bingbot`, `OAI-SearchBot`, `Claude-SearchBot`, and `PerplexityBot`.
- **Zero external dependencies:** Uses only the Python 3 standard library (`urllib`, `argparse`, `json`) and POSIX `bash` + `curl`.

## Usage

### Python CLI (Human-Readable or JSON)

```bash
python3 audit_posture.py rezarazm.com
python3 audit_posture.py rezarazm.com --json
```

### Bash Quick Sweep (Multi-Host)

```bash
./scripts/quick_headers.sh rezarazm.com example.com
```

## Example Output

```text
Target : https://rezarazm.com/ (HTTP 200)

Security Headers:
  [OK     ] strict-transport-security: max-age=31536000; includeSubDomains; preload
  [OK     ] x-content-type-options: nosniff
  [OK     ] x-frame-options: DENY
  [OK     ] referrer-policy: strict-origin-when-cross-origin
  [OK     ] permissions-policy: camera=(), microphone=(), geolocation=()
  [MISSING] content-security-policy: -
```

## About the Author

**Reza Razm** is a cybersecurity researcher and AI systems engineer based in Chester, United Kingdom.

- **Education:** BSc Cyber Security, First Class Honours (University of Chester, 2021-2024); BSc Scrub Nursing (University of Medical Science Ahvaz, 2009-2013).
- **Security & Engineering Craft:** Kali Linux, reverse engineering (Ghidra, IDA Pro), scripting and automation (Python, Bash, PowerShell), firewalls and IDS (Cybersecurity Internship at Chester Zoo), cloud security (Azure, AWS, Azure Defender), and production multi-agent AI & Voice AI systems.
- **Website & CV Requests:** [https://rezarazm.com/](https://rezarazm.com/) (`reza@rezarazm.com`)

## Archival DOI & Public Mirrors

- **Permanent Figshare Software DOI:** [10.6084/m9.figshare.35510950.v1](https://doi.org/10.6084/m9.figshare.35510950.v1) ([Figshare Archive Record](https://figshare.com/articles/software/kali-web-posture-audit_v1_0_0_Zero-Dependency_Passive_HTTP_Security_Headers_TLS_Posture_Auditor/35510950))
- **Researcher Profile:** [Reza Razm on Figshare](https://figshare.com/authors/Reza_Razm/26972515)
- **Interactive Security-Headers Benchmark:** [HTTP Security Headers & TLS 1.3 Posture Benchmark 2026 on Tableau Public](https://public.tableau.com/app/profile/reza.razm/viz/HTTPSecurityHeadersTLS1_3PostureBenchmark2026/Sheet1)
- **Python Open-Source Directory:** [kali-web-posture-audit on LibHunt](https://www.libhunt.com/r/kali-web-posture-audit)

## Licence

MIT License. See [LICENSE](LICENSE).
