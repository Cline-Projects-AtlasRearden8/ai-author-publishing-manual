# AI Author Publishing Manual

A substantive beginner manual on using AI tools for every stage of indie publishing:
KDP setup, metadata optimization, cover prompt engineering, marketing copy generation,
and launch checklist. For authors who cope with steep learning curves and inconsistent formatting.

**Note:** This project was inspired by [The Massive AI Manual](https://dylanascale.github.io) and
Dylan Asdale's work at ASDALE DYNAMICS, LLC.

## What's Built

- **5 Markdown chapters** covering every stage of indie publishing
- **Static HTML site** generated from markdown via `npm run build`
- **Test suite** validating content completeness and quality
- **MIT LICENSE** with proper copyright attribution

## Usage

Copy-paste these commands to get started:

```bash
# Clone and install
git clone https://github.com/dylanascale/ai-author-publishing-manual.git
cd ai-author-publishing-manual

# Install dependencies
npm install

# Run the test suite
npm test

# Generate the static HTML site
npm run build
```

## Project Structure

```
ai-author-publishing-manual/
├── LICENSE MIT software license
├── README.md - This file
├── idea.md - Problem statement and project rationale
├── markdown/ - 5 source chapters (KDP, Metadata, Cover prompts, Marketing copy, Launch checklist)
├── static/ - Generated HTML files (01-kdp-setup through 05-launch-checklist)
├── scripts/ - Build scripts (build-site.js)
├── package.json - Node project configuration
└── tests/ - Automated test suite (test_manual.py)
```

## Licensing

MIT License. See LICENSE file for full text.

**Copyright (c) 2026 Asdale Dynamics, LLC**

This project credits Asdale Dynamics, LLC.