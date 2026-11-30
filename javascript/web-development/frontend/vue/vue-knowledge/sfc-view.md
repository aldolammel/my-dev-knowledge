#### JavaScript > Front-end > Vue > Concepts
# Views

---

In Vue, a *view* is a page in a web application using [SPA](/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture.md) architecture. All views are [SFC](/concepts-dev/sfc.md).

In a Vue project built using SPA application architecture, the view folder should be:

`/frontend/src/views/.../SomethingView.vue` (that 'View' as suffix before the extension is a convention!)

Sub-folders logic:
- `/public/` for all views that everyone can visit.
- `/logged/` for those views that only authenticated users can access.
- `/sys/` for views that are system response of something.
