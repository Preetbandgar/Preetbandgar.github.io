# Portfolio SEO maintenance

## Edit and build

1. Edit homepage content in `_includes/*.html`. Edit its title and description in `_includes/home.template`. Edit other page titles, descriptions and visible content in their HTML files.
2. Run `python3 scripts/build_home.py`. This assembles the homepage, synchronizes canonical URLs, social metadata and JSON-LD across public pages, and regenerates `sitemap.xml` and `robots.txt`.
3. Run `python3 scripts/check_seo.py` and `python3 -m unittest discover -s tests -v`.
4. Preview with `python3 -m http.server 8000`. Check phone and desktop layouts, navigation, photos, journal disclosures, videos and CV.
5. Commit sources and generated files together, open a PR, review it, then merge only with owner approval. The CI workflow validates changes; it neither merges nor deploys PR branches. Existing GitHub Pages deployment remains unchanged.

The generated `SEO` block is maintained by `scripts/build_seo.py`. Do not edit it alone. Shared identity and social image values live in that script. There are no extra runtime dependencies or paid services.

## Add a project or journal entry

- Create a complete public HTML document with its own accurate title, meta description and visible main heading. Link to it from the project archive or build journal with a real `<a href>` link.
- Use the existing journal script for a dated draft: `python3 scripts/new_build_entry.py YYYY-MM-DD "Actual work title"`. Use the actual date of the work.
- Drafts receive a `robots` `noindex` directive and a `DRAFT` comment. Complete the text and evidence, remove both markers, link the finished entry from the journal, and run the build. Do not block crawling with robots.txt: crawlers must read `noindex`.
- Standalone finished pages are discovered automatically. Journal sections inside the robot page are fragments, not separate sitemap entries.
- The sitemap includes canonical full HTML pages, excluding fragments, verification, scripts, documentation, assets, drafts and `noindex` pages. PDFs and videos remain accessible and linked; they are not portfolio HTML pages in this sitemap.
- Directory indexes use `/` and `/projects/`; individual pages keep their existing case-sensitive `.html` paths. Existing `index.html` links still work and carry canonical signals. Do not rename established URLs without a migration plan.
- No synthetic `lastmod`, `priority` or `changefreq` values are generated. If adding `lastmod` later, use verified dates of substantive changes, not the current build time.

## Keep claims and identity accurate

Use completed tests and original evidence. Label planned hardware, navigation and cloud integration as planned. Do not infer employment, years of experience, awards, aggregate success rates or credentials from project names.

Person markup uses the existing public name, professional role, portrait and LinkedIn/GitHub links. Do not add date of birth, street address, phone number or other private information. Only the homepage is a `ProfilePage`; project documents are `WebPage` records, and the archive is a `CollectionPage`. These types describe the published content, not an endorsement or guaranteed rich result.

## Google Search Console after merging

1. Wait for GitHub Pages to deploy the approved merge.
2. Open `https://preetbandgar.github.io/sitemap.xml` and `https://preetbandgar.github.io/robots.txt` and confirm HTTP 200 with the expected contents.
3. Submit `https://preetbandgar.github.io/sitemap.xml` in the verified property's **Sitemaps** screen.
4. Inspect the homepage and priority robotics case-study URLs. Run **Test live URL**, then request indexing where appropriate. The prior homepage request does not need repeated daily submissions.
5. Validate deployed markup using [Google Rich Results Test](https://search.google.com/test/rich-results) and [Schema.org Validator](https://validator.schema.org/). A valid generic WebPage or WebSite is not necessarily a Google rich-result type.
6. After recrawling, inspect the Google-selected canonical and Page Indexing reports. Review Performance by page and query for name searches, ROS 2, Nav2 and relevant robotics terms. Search Console data and indexing may take time to update.
7. Keep `google9c7008279423db5a.html` at its current path with its exact contents.

## Periodic checks

Run the checks whenever pages or assets change. Monthly, review Search Console indexing, sitemap processing and broken external evidence links. Retest responsiveness and performance after media or layout changes. Keep old journal URLs and evidence intact. Check that shared social cards still represent the site when replacing `assets/images/og-card.jpg` (currently 1200×630).

Google AI Overviews and AI Mode use ordinary Search eligibility: an indexed page that can appear with a snippet. There is no special AI schema or text file required, and these changes cannot guarantee ranking, indexing, a knowledge panel or inclusion in AI answers. Maintain clear text, crawlable links, accurate structured data and first-hand engineering evidence.

## Repository About settings

If connector administration is unavailable, use the repository's **About → gear** control:

- Description: `Pritam Bandgar’s robotics software portfolio: ROS 2, Python, Nav2, Gazebo, micro-ROS build journals and selected DevOps projects.`
- Website: `https://preetbandgar.github.io/`
- Topics: `robotics`, `ros2`, `python`, `nav2`, `slam`, `gazebo`, `micro-ros`, `esp32`, `portfolio`, `github-pages`, `devops`

These are repository settings, not Git files; a PR cannot change them.

## Official references

- [Google: build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Google: canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google: robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt)
- [Google: title links](https://developers.google.com/search/docs/appearance/title-link)
- [Google: snippets](https://developers.google.com/search/docs/appearance/snippet)
- [Google: ProfilePage structured data](https://developers.google.com/search/docs/appearance/structured-data/profile-page)
- [Google: AI features](https://developers.google.com/search/docs/appearance/ai-features)
- [Schema.org: Person](https://schema.org/Person), [ProfilePage](https://schema.org/ProfilePage), [WebSite](https://schema.org/WebSite)
