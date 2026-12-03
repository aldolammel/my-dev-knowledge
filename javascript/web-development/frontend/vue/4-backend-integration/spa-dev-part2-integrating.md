#### JavaScript > Front-end > Vue
# Integrating back-end and front-end for SPA

---
## Before:
- This roadmap is part of the integration between back-end and front-end: [/javascript/web-development/frontend/vue/4-backend-integration/\_integrating-roadmap](/javascript/web-development/frontend/vue/4-backend-integration/_integrating-roadmap.md)
- Assuming the initial development roadmap is completely done: [/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial](/javascript/web-development/frontend/vue/3-frontend-initial-development/spa-dev-part1-initial.md)

---
## 1) (If applicable) Authentication integration:
- [x] Integration based on the project strategy: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

---
## x) (If applicable) Feature integration:
(Repeatable) For each project feature that demands integration between back and front:
- [ ] You already have the feature endpoint available ?????????????????????????????????????????????????????????????????????????????????????????????????????????????
- [ ] (If applicable) For TypeScript, declare the types in `/frontend/src/types/<endpointname>.ts`:
E.g.:
```ts
// e.g. /profile.ts:
export interface ProfileData {
	lang_writing: string;
	country: string;
	bio: string;
	avatar: string | null;
	url: string;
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

export const usersApi = {
    async profile(username: string): Promise<PublicProfile> {
        const { data } = await http.get<PublicProfile>(`api/users/${encodeURIComponent(username)}/`);
        return data;
    },
};
```
- [ ] xxxxxxxxxxxxxx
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




