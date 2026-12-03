#### JavaScript > TypeScript
# Declaring types in TS

---
## Common case:
E.g. in `/types/user.ts`:
```ts
export interface User {
  id: number;
  email: string;
  username: string;
}
```

---
## Creating a nested one:
E.g. in `/types/user_profile.ts`:
```ts
export interface UserProfileData {
	country: string;
	bio: string;
	avatar: string | null;
	url: string;
	created_at: string;
}

export interface PublicUser {
	// id: number;
	username: string;
	user_profile_data: UserProfileData;  // calling the previous declaration.
}
```

---
