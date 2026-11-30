#### JavaScript > Front-end > Vue
# Integrating back-end and front-end for SPA

---
## Before:
- This roadmap is part of the integration between back-end and front-end: [/javascript/web-development/frontend/vue/4-backend-integration/\_integrating-roadmap](/javascript/web-development/frontend/vue/4-backend-integration/_integrating-roadmap.md)
- Assuming the initial development roadmap is completely done: [/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial](/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial.md)

---
## 1) Confirm with back-end team if the basic endpoints are ready for the front-end:

| Method | Path                | Behavior                                                            |
| ------ | ------------------- | ------------------------------------------------------------------- |
| GET    | `/api/auth/csrf/`   | `@ensure_csrf_cookie`, returns 204                                  |
| POST   | `/api/auth/login/`  | `authenticate` + `login`, returns the user (400 on bad credentials) |
| POST   | `/api/auth/logout/` | `logout`, returns 204                                               |
| GET    | `/api/auth/me/`     | returns the user, or 401/403 if anonymous                           |

---
## 2) (If applicable) Authentication integration:
- [ ] 2.1) Prepare Node.js to work easily with HTTP requests (using Axios): [/javascript/web-development/frontend/vue/component-libraries/axios/authentication-strategy](/javascript/web-development/frontend/vue/component-libraries/axios/authentication-strategy.md)
- [ ] 2.2) Define the authentication Pinia store: [/javascript/web-development/frontend/vue/component-libraries/pinia/1-overview-how-to-create-data](/javascript/web-development/frontend/vue/component-libraries/pinia/1-overview-how-to-create-data.md)
- [ ] 2.3) Integrate authentication with back-end.
- [ ] 2.4) Connect the router guards to the actual authentication state.
- [ ] 2.5) Implement login, account creation, logout, and password recovery flows.

---
## 3) (If applicable) Feature integration:
- [ ] 3.1) Building the project's special feature 1
- [ ] 3.2) Building the project's special feature 2
- [ ] 3.3) Building the project's special feature 3
- [ ] 3.4) User profile management.
- [ ] 3.5) Account management.

---
## 4) Finalization:
- [ ] 4.1) (If applicable) Internationalization.
- [ ] 4.2) SEO and metadata.
- [ ] 4.3) Error handling and loading states.
- [ ] 4.4) Responsive behavior and visual refinement.

---

Done.




