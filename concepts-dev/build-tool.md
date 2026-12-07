#### Dev concepts
# Build-tool

---

In web development, a *build tool* automates turning your source code and assets into clean, optimized files that browsers can run quickly.
## What it typically does:
- **Transpiles & compiles:** Converts TypeScript, JSX, or modern JavaScript into browser-compatible code, and compiles preprocessors like Sass or Tailwind CSS into standard CSS.
- **Bundles & resolves dependencies:** Traces `import` statements across modules and packages them into structured files.
- **Optimizes for production:** Minifies code, strips unused dead code (`tree-shaking`), hashes filenames for caching, and optimizes assets.
- **Powers local development:** Runs a dev server with fast hot module replacement so edits appear immediately.

==Important==
*Build tools* differ slightly from *task runners* like `npm` scripts or Make, which just run commands you define, though modern build tools often handle both.

---



