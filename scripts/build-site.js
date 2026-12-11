#!/usr/bin/env node
// Build script: generates static HTML from markdown files
const fs = require('fs');
const path = require('path');

const MARKDOWN_DIR = path.join(__dirname, '..', 'markdown');
const STATIC_DIR = path.join(__dirname, '..', 'static');

if (!fs.existsSync(STATIC_DIR)) {
  fs.mkdirSync(STATIC_DIR, { recursive: true });
}

const markdownFiles = fs.readdirSync(MARKDOWN_DIR).filter(f => f.endsWith('.md'));

for (const markdownFile of markdownFiles) {
  const markdownPath = path.join(MARKDOWN_DIR, markdownFile);
  const htmlFile = markdownFile.replace('.md', '.html');
  const htmlPath = path.join(STATIC_DIR, htmlFile);

  let content = fs.readFileSync(markdownPath, 'utf-8');

  // Simple markdown to HTML conversion
  content = content.replace(/^# (.+)$/gm, '<h1>$1</h1>');
  content = content.replace(/^## (.+)$/gm, '<h2>$1</h2>');
  content = content.replace(/^### (.+)$/gm, '<h3>$1</h3>');
  content = content.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  content = content.replace(/_(.+?)_/g, '<em>$1</em>');
  content = content.replace(/\[(.+?)\]\((.+?)\)/g, '<a href="$2">$1</a>');
  content = content.replace(/```\n([\s\S]+?)\n```/g, '<pre><code>$1</code></pre>');
  content = content.replace(/^---$/m, '<hr>');

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${markdownFile.replace('.md', '')} - AI Author Publishing Manual</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 800px; margin: 0 auto; padding: 2rem; line-height: 1.6; }
    h1, h2, h3 { color: #333; }
    pre { background: #f4f4f4; padding: 1rem; border-radius: 4px; overflow-x: auto; }
    code { font-family: monospace; background: #e8e8e8; padding: 0.2em 0.4em; border-radius: 3px; }
    a { color: #3498db; }
    hr { border: none; border-top: 1px solid #ddd; margin: 2rem 0; }
  </style>
</head>
<body>
  ${content}
</body>
</html>`;

  fs.writeFileSync(htmlPath, html);
  console.log(`Generated: static/${htmlFile}`);
}

console.log('Build complete!');