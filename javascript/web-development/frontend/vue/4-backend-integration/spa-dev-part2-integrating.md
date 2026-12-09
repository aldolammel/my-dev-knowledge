#### JavaScript > Front-end > Vue > Developing > Integration
# Integrating back-end and front-end for SPA

---
## Before:
- [x] This roadmap is part of the integration between back-end and front-end: [/javascript/web-development/frontend/vue/4-backend-integration/\_integrating-roadmap](/javascript/web-development/frontend/vue/4-backend-integration/_integrating-roadmap.md)
- [x] Assuming the initial development roadmap is completely done: [/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial](/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial.md)
- [x] Don't be concern about art design matters. Your focus here should be the front-end structure and logics.

---
## 1) (If applicable) Authentication integration:
- [x] 1.1) Integration based on the project strategy: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

- [x] 1.2) (If applicable) Integration of the registration form on front-end: [/javascript/web-development/frontend/vue/4-backend-integration/registration-form-integration](/javascript/web-development/frontend/vue/4-backend-integration/registration-form-integration.md)

---
## x) (If applicable) Feature integration:
(Repeatable) For each project feature that demands integration between back and front:
- [ ] You already have the feature endpoint available ?????????????????????????????????????????????????????????????????????????????????????????????????????????????
- [ ] (If applicable) For TypeScript, declare the types in `/frontend/src/types/<endpointname>.ts`:
E.g.:
```ts
// e.g. /profile.ts:
export interface ProfileData {
	//country: string;
	bio: string;
	//avatar: string | null;
	//url: string;
	created_at: string;
}

export interface PublicProfile {
	id: number;
	username: string;
	profile_data: ProfileData;  // a nested serializer!
}
```
- [ ] Create the *service module* that encapsulates HTTP requests for a specific feature/resource in `/frontend/src/api/<endpointname>.ts`:
E.g.:
```ts
import { http } from "@/api/http";
import type { PublicProfile } from "@/types/profile";
import { FEATURENAME_API_BASE_PATH } from "@/consts";

export const usersApi = {
    async profile(username: string): Promise<PublicProfile> {
        const { data } = await http.get<PublicProfile>(`${FEATURENAME_API_BASE_PATH}users/${encodeURIComponent(username)}/`);
        return data;
    },
};
```
- [ ] Develop dynamically each component that composed this feature. You should basically use:
	- [Props](/javascript/web-development/frontend/vue/vue-knowledge/5.1-props.md)
	- [Emits](/javascript/web-development/frontend/vue/vue-knowledge/5.2-emits.md)
	- xxxx
	- xxxx
- [ ] xxxxxxxx
- [ ] xxxxxxxxxx

---
## x) Finalization:
- [ ] x.1) (If applicable) Internationalization.
- [ ] x.2) SEO and metadata.
- [ ] x.3) Error handling and loading states.
- [ ] x.4) Responsive behavior and visual refinement.

---

Done.




