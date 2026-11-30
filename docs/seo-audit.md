# Technical SEO audit — 30 November 2026

Repository baseline: `2be9f524e537728c7a78f60c5054f1f5285e126a` on `main`.
Implementation branch: `seo-improvements`. No approval to merge or deploy is implied.

## Scope and method

Reviewed the complete tracked file inventory, all 13 public HTML pages, seven homepage section fragments, homepage template, shared CSS/JavaScript, build and journal scripts, maintenance documentation and asset references. The Google verification HTML file is a verification endpoint, not a portfolio page. No genuine project pages were removed or renamed. The two existing journal entries remain sections within the physical-robot page, not standalone URLs.

## Before and after

| Area | Baseline | Implemented branch |
| --- | --- | --- |
| Sitemap | Missing locally; live endpoint 404 | Valid XML with 13 canonical portfolio page URLs; automatic regeneration |
| robots.txt | Missing locally; live endpoint 404 | Allows crawling and points to the absolute sitemap URL |
| Canonical URLs | 0 of 13 pages | 13 of 13; directory indexes use `/` and `/projects/` |
| Titles/descriptions | All present; some generic or lengthy titles | Unique, focused titles; homepage and physical-build descriptions updated; useful existing descriptions retained |
| Identity schema | None | Linked Person and WebSite entities; homepage ProfilePage with Person as mainEntity |
| Other page schema | None | WebPage for case studies/CV/certificates; CollectionPage for archive |
| Professional identity | Existing visible LinkedIn/GitHub links | Exact existing public profiles linked through Person.sameAs |
| Sharing metadata | Basic Open Graph and Twitter card type | Consistent URL, site name, title, description, image dimensions and alt; explicit Twitter image/title/description |
| Build persistence | Homepage regenerated from fragments | Template and generated page stay synchronized; existing build now refreshes SEO and sitemap |
| Future journal pages | Cloned project metadata; no draft indexing directive | Unique metadata/canonical; drafts noindex and omitted from sitemap until publication |
| Automation | No validation workflow | Read-only GitHub Actions workflow checks SEO, regeneration and five regression tests |
| Internal links/resources | No missing local targets or fragments | No missing local targets or fragments |
| External evidence | One old Actions run returns 404 | Replaced with verified CI workflow definition, accurately labeled as a workflow |
| Ownership verification | Present and HTTP 200 | Preserved byte-for-byte |
| Repository About | Empty description, website and topics | Description, website and 11 relevant topics saved and verified in GitHub |

## Validation results

- `python3 scripts/check_seo.py`: PASS for all 13 pages. Checks canonical/social consistency, JSON parsing and required identity/page relationships, sitemap coverage, unique titles/descriptions, local files/fragments, language, viewport, one H1 per page, image alt presence and verification contents.
- `python3 -m unittest discover -s tests -v`: PASS, five tests covering canonical paths and case, idempotence/body preservation, draft/noindex exclusion, new-page discovery and copied-shell metadata replacement.
- Repeated `python3 scripts/build_home.py`: deterministic output; second run makes no additional SEO changes.
- Real `scripts/new_build_entry.py` exercised in an isolated temporary copy: unique entry canonical and sharing URL, draft noindex and exclusion from sitemap. No test entry added to the portfolio.
- `git diff --check`: PASS.
- All 13 page bodies were byte-for-byte unchanged after metadata work. The final additional body edit is limited to the broken EcomTelemetry Actions URL and its truthful link label. CSS, JavaScript, images, videos, PDFs, journal entries and all other page bodies are unchanged.
- Google verification blob remains `5ce47e0b6d65cc98a10c1a8f6d0b1167c210bf11`.
- Existing social card inspected: appropriate robotics identity, 1200×630 JPEG, retained unchanged.
- Baseline live HTTP checks: all 13 public pages and verification endpoint returned 200; no X-Robots-Tag restriction observed on those responses. Root homepage also returned 200. Existing public HTML contains no noindex directive.
- 59 URL HEAD checks: 54 HTTP 200, three 404 (missing sitemap, missing robots.txt, old Actions run), one 429 (Google Drive), one 999 (LinkedIn). GitHub API separately confirmed the old Actions run 404 and the replacement workflow file's existence. HTTP 200 for certificates does not verify that the document belongs to the correct course; preserve prior manual certificate-review requirement.

## Limits and follow-up findings

- LinkedIn and Google Drive automated checks were inconclusive (999/429). Check those existing public links manually; do not remove or relabel them as broken without evidence.
- Responsive viewport metadata, CSS breakpoints, native journal disclosure controls, skip links, focus styles, labeled navigation buttons and image alt attributes are present. Source checks are not a full WCAG audit. The existing lightbox has no complete Tab focus trap; consider a separate accessibility change after review.
- Browser-rendered mobile/layout testing could not run: the installed Chromium launcher has no browser executable and the browser download endpoint was unavailable. No Lighthouse, Core Web Vitals, contrast certification or full accessibility pass is claimed. CSS and rendering scripts are untouched by this branch.
- JSON-LD has passed local syntax/relationship checks against the documented Schema.org types. Google Rich Results Test and Schema.org Validator checks on the deployed version remain manual after the approved merge. No Google indexing/ranking result is claimed.
- The live site remains the baseline until the owner approves a merge and GitHub Pages deploys it. CI execution on GitHub must be checked after the PR is created.
- Repository About fields were updated through authenticated GitHub controls and verified after reload.

## Every changed or added file

| File | Change |
| --- | --- |
| `.gitignore` | Ignore Python cache output from builds/tests |
| `.github/workflows/seo-check.yml` | Read-only checks on PRs/main and manual runs |
| `README.md` | Build/check instructions; removes references to absent preview builder |
| `_includes/home.template` | Homepage title/description, canonical, social metadata and identity graph |
| `index.html` | Regenerated homepage metadata |
| `certificates.html` | Focused title and SEO graph/social/canonical metadata |
| `cv.html` | Focused role-specific CV title and SEO metadata |
| `projects/index.html` | Descriptive archive title and CollectionPage metadata |
| `projects/EcomTelemetry-App.html` | SEO metadata; replaces broken run link with verified workflow definition |
| `projects/FullStack-Blogging-App.html` | Shorter factual title and SEO metadata |
| `projects/Terraform-aws-eks.html` | SEO metadata; useful existing title/description retained |
| `projects/Yelp-Camp-Web-App.html` | SEO metadata; existing attribution/content retained |
| `projects/physical-differential-drive-robot.html` | Build-journal title/description and SEO metadata; journal unchanged |
| `projects/ros2-mobile-robot-gazebo.html` | ROS 2/Gazebo title and SEO metadata; no added EKF accuracy claims |
| `projects/ros2-multi-node-control.html` | Turtlesim-specific title and SEO metadata |
| `projects/ros2-robotics-workspace.html` | Python/Docker title and SEO metadata |
| `projects/turtlebot3-autonomous-navigation.html` | TurtleBot3/Nav2/SLAM title and SEO metadata |
| `robots.txt` | Crawl allowance and sitemap reference |
| `sitemap.xml` | Generated canonical URLs for the 13 genuine public pages |
| `scripts/build_home.py` | Calls SEO/sitemap generation after assembling homepage |
| `scripts/build_seo.py` | Standard-library metadata and sitemap generator; `--check` mode |
| `scripts/check_seo.py` | SEO, internal link/resource and basic markup validation |
| `scripts/new_build_entry.py` | Refreshes cloned metadata, marks drafts noindex, fixes inherited first-entry fragment |
| `tests/test_seo.py` | Five focused regression tests |
| `docs/seo-maintenance.md` | Editing, publication, Search Console, identity and maintenance instructions |
| `docs/seo-audit.md` | This before/after audit, file inventory and validation limits |

## Remaining owner actions

1. Review the PR and approve merging only when satisfied. No merge has been performed.
2. After deployment, submit the sitemap in Search Console; inspect the homepage and key robotics pages and request indexing as needed.
3. Run Rich Results Test/Schema.org Validator on deployed pages, and review mobile/desktop behavior.
4. Review LinkedIn, dissertation sharing and course certificate destinations manually.
5. Review Search Console indexing/canonical reports after recrawling. Follow the long-term instructions and official references in [SEO maintenance](seo-maintenance.md).

Google's AI features need normal Search eligibility; there is no special AI markup requirement. Structured data and crawl signals do not guarantee indexing, ranking, a knowledge panel or inclusion in AI results.
