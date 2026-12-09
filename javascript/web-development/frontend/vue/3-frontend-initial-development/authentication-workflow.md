#### JavaScript > Front-end > Vue > Initial development
# Authentication work-flow

---
## In [SPA](/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture.md) architecture:

1. **`/stores/auth.ts`** (or in Django project's, **`/stores/accounts.ts`**)**:** 
	- Holds reactive auth state and actions where Pinia stores user authentication data.
2. **`/composables/useAuth.ts`:** 
	- Reads `auth.ts` and exposes auth status and permission helpers to the front-end. Basically it's what you import to views, components, and layouts!
3. **`/router/guards.ts`:**
	- Controls route access and redirects based on auth status from `useAuth.ts`.

---
## In [MPA](/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture.md) architecture:
Soon...

---
## Authentication-simulation:
Faster solution for initial front-end development: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)
## Authentication strategies:
[/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)







