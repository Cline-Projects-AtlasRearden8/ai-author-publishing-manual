# STATUS: AI Author Publishing Manual

## What Was Built

This project is a substantive beginner manual on using AI tools for every stage of indie publishing,
delivered as Markdown docs plus a static HTML site.

### Content

- **5 Markdown chapters** in `markdown/`, each 350+ words:
  - `01-kdp-setup.md` - KDP account setup, manuscript preparation, cover specs, uploading
  - `02-metadata-optimization.md` - Book discovery, keywords, categories, description optimization
  - `03-cover-prompt-engineering.md` - AI cover generation with DALL-E 3/Stable Diffusion, prompt structures, romance prompt library
  - `04-marketing-copy-generation.md` - AI-powered book descriptions, ad copy, social media posts, email newsletters
  - `05-launch-checklist.md` - Full 8-week to 2-month post-launch timeline, day-of play-by-play, tracking metrics

- **Static HTML site** generated from markdown via `scripts/build-site.js`, output in `static/`
  - 5 HTML pages: 01-kdp-setup through 05-launch-checklist

- **Test suite** in `tests/test_manual.py` validating:
  - All 5 required markdown files exist
  - Minimum 200 words per chapter, 3000+ total words (3520 total)
  - README has Usage section with copy-paste code block
  - LICENSE has exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`

- **Package configuration** with `package.json` supporting `npm test` and `npm run build`

- **MIT LICENSE** with copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`

### How to Run It

```bash
# 1. Clone and install
git clone https://github.com/dylanascale/ai-author-publishing-manual.git
cd ai-author-publishing-manual
npm install

# 2. Run the test suite
npm test
# ✓ All 4 tests pass (markdown files exist, word counts, README usage, license copyright)

# 3. Generate the static HTML site
npm run build
# ✓ Generates 5 HTML files in static/

# 4. Validate everything
npm run validate
# ✓ Runs tests + build
```

### Verification Results

- **Test suite**: 4/4 tests passing
- **Word count**: 3520 total across 5 chapters (min 3000 required)
- **Markdown files**: All 5 present and >= 200 words each
- **Static HTML**: 5/5 pages generated successfully
- **License**: Exact copyright line confirmed
- **README**: Usage section with code block confirmed

### Known Gaps

- No advanced markdown features (tables, footnotes) fully supported in HTML conversion
- Build script uses simple regex-based markdown-to-HTML; a full parser (marked/showdown) could be added
- No deployment script for publishing the static site to GitHub Pages or another host
- No configuration file for customizing the HTML template per chapter
- No search functionality on the generated static site
- No dark mode or responsive design beyond viewport meta tag
- AI tool integration guidance is conceptual/prompt-based, not API-connected