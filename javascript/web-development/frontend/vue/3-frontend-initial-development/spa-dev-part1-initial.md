#### JavaScript > Front-end > Vue
# Initial development roadmap for SPA

---
## Before:
- This roadmap is part of the initial development roadmap: [/javascript/web-development/frontend/vue/3-frontend-initial-development/\_initial-roadmap](/javascript/web-development/frontend/vue/3-frontend-initial-development/_initial-roadmap.md)
- What's SPA: [/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture](/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture.md)

---
## 1) Basic structure and navigation:
- [x] 1.1) Based on the sitemap, and don't waste time on design, just create every view as a SFC (`.vue`): [/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-sfc](/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-sfc.md)
- [x] 1.2) Navigation components - create every planned menu in `/frontend/src/components/navigation/`. Don't waste time coding now. Just create them with placeholders: [/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-a-menu](/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-a-menu.md)

---
## 2) SFC *layout* and routing architecture:
- [x] 2.1) (If applicable) Implement `PublicLayout.vue` and `LoggedLayout.vue`: [/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-sfc-as-layout](/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-sfc-as-layout.md)
- [x] 2.2) Vue Router: based on the app's sitemap document:
	- Refactor your `/frontend/src/router/index.ts` (or `.js`) as needed: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts).
	- (If applicable) Only for TypeScript projects, declare the types you are using in router: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts)
- [x] 2.3) Configure authentication route guards (initially using a simulator): [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)

---

Done.


