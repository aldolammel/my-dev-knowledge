#### JavaScript > Front-end > Vue > Developing > Integration
# Registration form

---
## Before:
- Assuming you are integrating back-end and front-end for SPA projects: [/javascript/web-development/frontend/vue/4-backend-integration/spa-dev-part2-integrating](/javascript/web-development/frontend/vue/4-backend-integration/spa-dev-part2-integrating.md)
- Assuming you've completed the authentication integration: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

---
## 1) Auth (accounts) API contract for registration
- [x] In case the back-end team didn't send the full *AUTH (ACCOUNTS) API CONTRACT* with registration matter, now ask them because you need everything to make possible the registration through the front-end:

**Registration needs:**

| Method | Endpoint                                | On sitemap                            | Auth | Request body                                                               | Success                                                       | Errors ([http status codes](/concepts-dev/http-status-code.md))                    |
| ------ | --------------------------------------- | ------------------------------------- | ---- | -------------------------------------------------------------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| POST   | `/api/accounts/register/`               | Create account > Registration         | No   | `{ username, email, password, password_confirm, lang_ui, accepted_terms }` | `201` `{ detail }` (confirmation email sent)                  | `400` field errors                                                                 |
| POST   | `/api/accounts/email/confirm/`          | E-mail successfully confirmed         | No   | `{ uid, token }`                                                           | `200` `{ detail }`                                            | `400` invalid or expired token                                                     |
| POST   | `/api/accounts/password/reset/`         | Password forgotten > Confirming email | No   | `{ email }`                                                                | `204` (always, to avoid revealing which emails exist)         | `400` malformed email                                                              |
| POST   | `/api/accounts/password/reset/confirm/` | Password reset email link             | No   | `{ uid, token, new_password }`                                             | `204`                                                         | `400` invalid token or weak password                                               |
| POST   | `/api/accounts/password/change/`        | Edit profile > Change password        | Yes  | `{ current_password, new_password }`                                       | `204`                                                         | `400` wrong current password or weak new one, `401` no session, `403` CSRF failure |
| POST   | `/api/accounts/email/change/`           | Edit profile > Change email           | Yes  | `{ new_email, password }`                                                  | `202` `{ detail }` (confirmation sent to the new address)     | `400` wrong password or invalid email, `401`, `403`                                |
| POST   | `/api/accounts/account/delete/`         | Delete account > Requesting           | Yes  | `{ password }`                                                             | `202 { detail }` (deletion requested)                         | `400` wrong password, `401`, `403`                                                 |

---

## 1) Declare the feature types:
- [x] In the existing `/frontend/src/types/accounts.ts` file, add this, based on the correct form fields you need:
```ts
//...

export interface RegisterPayload {
    username: string;
    email: string;
    lang_ui: string;
    password: string;
    password_confirm: string;
    accepted_terms: boolean;
}

export interface ConfirmEmailPayload {
    uid: string;
    token: string;
}
```

---
## 2) Edit the API layer:
- [x] In the existing `/frontend/src/api/accounts.ts`, add this snippet inside `accountsApi`, and add `RegisterPayload` and `ConfirmEmailPayload` to the type import:
```ts
import type { ..., RegisterPayload, ConfirmEmailPayload } from "@/types/accounts";

export const accountsApi = {
	//...
	
	async register(payload: RegisterPayload): Promise<void> {
		await http.post(`${ACCOUNTS_API_BASE_PATH}auth/register/`, payload);
	},
	async confirmEmail(payload: ConfirmEmailPayload): Promise<void> {
        await http.post(`${ACCOUNTS_API_BASE_PATH}auth/confirm-email/`, payload);
    },
    async resendConfirmation(email: string): Promise<void> {
	    await http.post(`${ACCOUNTS_API_BASE_PATH}auth/resend-confirmation/`, { email });
	},
};
```
==Important:== keep registration out of the Pinia store. It doesn't change auth state (no user is logged in afterwards), so a local `isSubmitting` in the view is enough!

---
## 3) Create a reusable functions:
- [x] 3.1) Create the `/frontend/src/utils/errors.ts` file to print out the form feedbacks (registration, login, etc):
```ts
import axios from "axios";

export type FieldErrors<T> = Partial<Record<keyof T, string[]>>;

// Extracts DRF field errors ({ field: [messages] }) from a 400 response:
export function extractFieldErrors<T>(error: unknown): FieldErrors<T> | null {
    if (!axios.isAxiosError(error) || error.response?.status !== 400) return null;
    const data = error.response.data;
    if (typeof data !== "object" || data === null) return null;
    return data as FieldErrors<T>;
}

// Django REST Framework - Throttle Rate:
export function isThrottledError(error: unknown): boolean {
    return axios.isAxiosError(error) && error.response?.status === 429;
}
```

- [x] 3.2) Add to the `/frontend/src/consts.ts` these constants to be used in validators next:
```ts
// ACCOUNTS FEATURE:
//...
export const INT_USERNAME_MIN = 3;  // Duplicated on back-end (<where>).
export const INT_USERNAME_MAX = 15;  // Duplicated on back-end (<where>).
```

- [x] 3.3) Create the `/frontend/src/utils/validators.ts` file that duplicate special validations from the back-end for registration form fields:
```ts
import { INT_USERNAME_MIN, INT_USERNAME_MAX } from "@/consts";

consts STR_FIELD_REQUIRED = "This field is required."

// It duplicates back-end validations to the front-end:
export function validateUsername(value: string): string | null {
	// Used to validate username on the registration form.
	const length = [...value].length;
	if (length < INT_USERNAME_MIN || length > INT_USERNAME_MAX) {
		return `Username must contain between ${INT_USERNAME_MIN} and ${INT_USERNAME_MAX} characters.`;
	}
	if (!/^\p{Ll}/u.test(value)) {
		return "Username must start with a lowercase letter.";
	}
	if (!/^[\p{Ll}\p{Nd}_.-]+$/u.test(value)) {
		return "Username can contain only lowercase letters, numbers, underscores, periods, and hyphens.";
	}
	return null;
}

export function validateEmail(value: string): string | null {
	if (!value.trim()) {
		return `${STR_FIELD_REQUIRED}`;
	}
	if (value.length > 255) {
		return "Use 255 characters or fewer.";
	}
	if (!/^\S+@\S+\.\S+$/.test(value)) {
		return "Enter a valid email address.";
	}
	return null;
}

export function validatePassword(value: string): string | null {
    if (!value) {
        return `${STR_FIELD_REQUIRED}`;
    }
    if ([...value].length < 8) {
        return "Password must contain at least 8 characters.";
    }
    if (/^\d+$/.test(value)) {
        return "Password can't be entirely numeric.";
    }
    return null;
}

export function validateRequired(value: string): string | null {
	return value.trim() ? null : `${STR_FIELD_REQUIRED}`;
}

export function validatePasswordMatch(password: string, confirmation: string): string | null {
	if (!confirmation) {
		return `${STR_FIELD_REQUIRED}`;
}

return password === confirmation ? null : "Passwords do not match.";
}
```

---
## 4) (If applicable / Optional) Creating drop-down menu for those fields that require it:
Case your form demands this kind of field, this solution is dynamic, so here it's using an example where languages are coming from another API. So, if the project has language drop-down (or something similar), don't forget to ask the back-end team for the API contract.

Here, the feature or sub-app's name I am using `<anothersubappname>` to make easier for you rename it.

- [x] 4.1) In `/frontend/src/consts.ts`, add it:
```ts
export const ANOTHERSUBAPPNAME_API_BASE_PATH = "api/<anothersubappname>/";  // <----- RENAME HERE, pointing to base path for the Language API.
export const DEFAULT_LANGUAGE = "en";  // Make sure this code is correct with the default language for the front-end UI!
```

- [x] 4.2) In `/frontend/src/types/<anothersubappname>.ts`:
```ts
export interface Language {
    name: string;
    code: string;
    supported_ui: boolean;
}
```

- [x] 4.3) In `/frontend/src/api/<anothersubappname>.ts`:
```ts
import { http } from "@/api/http";
import type { Language } from "@/types/<anothersubappname>";  // <----- RENAME HERE!
import { ANOTHERSUBAPPNAME_API_BASE_PATH } from "@/consts";  // <----- RENAME HERE!

export const anotherSubAppNameApi = {  // <----- RENAME THE CONSTANT NAME HERE!
    async languages(): Promise<Language[]> {
        const { data } = await http.get<Language[]>(`${ANOTHERSUBAPPNAME_API_BASE_PATH}languages/`);  // <----- RENAME HERE!
        return data;
    },
};
```

- [x] 4.4) In `/frontend/src/stores/<anothersubappname>.ts`:
```ts
import { computed, ref } from "vue";
import { defineStore } from "pinia";
import { anotherSubAppNameApi } from "@/api/<anothersubappname>";  // <----- RENAME HERE!
import type { Language } from "@/types/<anothersubappname>";  // <----- RENAME HERE!

export const useLanguagesStore = defineStore("languages", () => {
    const languages = ref<Language[]>([]);
    const isLoaded = ref(false);
    const isLoading = ref(false);
    const hasError = ref(false);

    const writingLanguages = computed(() => languages.value);
    const uiLanguages = computed(() => languages.value.filter((l) => l.supported_ui));

    async function load(): Promise<void> {
        if (isLoaded.value || isLoading.value) return;
        isLoading.value = true;
        hasError.value = false;
        try {
            languages.value = await anotherSubAppNameApi.languages();  // <----- RENAME HERE!
            isLoaded.value = true;
        } catch (error) {
            hasError.value = true;
            console.error("Loading languages failed:", error);
        } finally {
            isLoading.value = false;
        }
    }

    return { languages, isLoaded, isLoading, hasError, writingLanguages, uiLanguages, load };
});
```

---
## 5) Integrating the SFC where the registration form lives:
- [x] 5.1) Add in `/frontend/src/consts.ts`:
```ts
// ACCOUNTS FEATURE:
//...
export const INT_RESEND_COOLDOWN = 300; // (If working with Django): Duplicated on back-end (/apps/accounts/views.py)
```

- [x] 5.2) Create or edit the equivalent to this SFC, `/frontend/src/views/public/CreateAccountView.vue`, working first its `<script>` layer:
```html
<script setup lang="ts">
import { reactive, ref, computed, onMounted, onBeforeUnmount } from "vue";
import { storeToRefs } from "pinia";
import { accountsApi } from "@/api/accounts";
import { useLanguagesStore } from "@/stores/<anothersubappname>";  // <---- RENAME IT
import { INT_RESEND_COOLDOWN, DEFAULT_LANGUAGE } from "@/consts";
import { extractFieldErrors, isThrottledError, type FieldErrors } from "@/utils/errors";
import type { RegisterPayload } from "@/types/accounts";
import {
	validateUsername,
	validateEmail,
	validatePassword,
	validateRequired,
	validatePasswordMatch,
} from "@/utils/validators";

// Declarations:
const isSubmitting = ref(false);
const isSubmitted = ref(false);
const showPassword = ref(false);
const generalError = ref("");
const isResending = ref(false);
const serverErrors = ref<FieldErrors<RegisterPayload>>({});
const resendFeedback = ref<{ type: "success" | "error"; text: string } | null>(null);
const cooldown = ref(0);

// Declarations > Reactive:
const form = reactive<RegisterPayload>({
	// The form state has the same shape as the API payload, so no field mapping is needed:
	username: "",
	email: "",
	lang_ui: DEFAULT_LANGUAGE,
	password: "",
	password_confirm: "",
	accepted_terms: false,
});

// Declarations > Stores:
const languagesStore = useLanguagesStore();
const {
	uiLanguages,
	isLoading: isLoadingLanguages,
	hasError: hasLanguagesError,
} = storeToRefs(languagesStore);

// Declarations > computed:
const passwordMismatch = computed(
    () => form.password_confirm !== "" && form.password !== form.password_confirm
);

// Declarations > Others:
let cooldownTimer: ReturnType<typeof setInterval> | undefined;

// Methods:
function startCooldown(): void {
	clearInterval(cooldownTimer);
	cooldown.value = INT_RESEND_COOLDOWN;
	cooldownTimer = setInterval(() => {
		cooldown.value -= 1;
		if (cooldown.value <= 0) clearInterval(cooldownTimer);
	}, 1000);
}
async function onResend(): Promise<void> {
	isResending.value = true;
	resendFeedback.value = null;
	try {
		await accountsApi.resendConfirmation(form.email.trim());
		resendFeedback.value = {
			type: "success",
			text: "A new confirmation email is on its way.",
		};
		startCooldown();
	} catch (error) {
		const isThrottled = isThrottledError(error);
		resendFeedback.value = {
			type: "error",
			text: isThrottled
				? "Too many attempts. Please try again later."
				: "Something went wrong. Please try again.",
		};
		if (!isThrottled) console.error("Resend confirmation failed:", error);
	} finally {
		isResending.value = false;
	}
}
function clearServerError(field: keyof RegisterPayload): void {
	delete serverErrors.value[field];
}
function onPasswordInput(): void {
    clearServerError("password");
    if (!form.password_confirm) return;
    const error = validatePasswordMatch(form.password, form.password_confirm);
    if (error) {
        serverErrors.value.password_confirm = [error];
    } else {
        clearServerError("password_confirm");
    }
}
async function onSubmit(): Promise<void> {
    generalError.value = "";
    serverErrors.value = {};

    const usernameError = validateUsername(form.username.trim());
    const emailError = validateEmail(form.email.trim());
    const langUiError = validateRequired(form.lang_ui);
    const passwordError = validatePassword(form.password);
    const passwordConfirmError = validatePasswordMatch(
        form.password,
        form.password_confirm,
    );
    const clientErrors: FieldErrors<RegisterPayload> = {};

    if (usernameError) clientErrors.username = [usernameError];
    if (emailError) clientErrors.email = [emailError];
    if (langUiError) clientErrors.lang_ui = [langUiError];
    if (passwordError) clientErrors.password = [passwordError];
    if (passwordConfirmError) clientErrors.password_confirm = [passwordConfirmError];
    if (!form.accepted_terms) {
        clientErrors.accepted_terms = ["You must accept the Terms of Use."];
    }

    if (Object.keys(clientErrors).length > 0) {
        serverErrors.value = clientErrors;
        return;
    }

    isSubmitting.value = true;

    try {
        await accountsApi.register({
            ...form,
            username: form.username.trim(),
            email: form.email.trim(),
        });

        isSubmitted.value = true;
        startCooldown();
    } catch (error) {
        const fieldErrors = extractFieldErrors<RegisterPayload>(error);
		if (fieldErrors) {
			serverErrors.value = fieldErrors;
		} else if (isThrottledError(error)) {
			generalError.value =
				"Too many attempts. Please try again later.";
		} else {
			generalError.value = "Something went wrong. Please try again.";
			console.error("Registration failed:", error);
		}
	} finally {
		isSubmitting.value = false;
	}
}

// Mounting:
onBeforeUnmount(() => clearInterval(cooldownTimer));
//onMounted(() => {
//	otherFieldExampleStore.load();
//	languagesStore.load();
//});
onMounted(() => languagesStore.load());

// Custom HTML <head>:
// Reserved space...
</script>
```
- [x] 5.3) Now, its `<template>` layer: 
```html
<template>
    <!-- CreateAccountView - START -->
    <main>
        <section>
            <div v-if="isSubmitted" role="alert">
                <!-- Success message -->
				<div class="alert alert-success" role="status">
					<h2>Almost there!</h2>
					<p>We sent a confirmation link to <strong>{{ form.email }}</strong>. Open it to activate your account.</p>
				</div>
				<!-- Resend feedback -->
				<div
					v-if="resendFeedback"
					class="alert"
					:class="`alert-${resendFeedback.type}`"
					role="status"
                >
				{{ resendFeedback.text }}
				</div>
				<!-- Resend email -->
				<div class="resend-container">
					<span>Didn't receive it?</span>
					<button
						type="button"
						:disabled="isResending || cooldown > 0"
						@click="onResend"
                    >					
						<span v-if="isResending">Sending...</span>
						<span v-else-if="cooldown > 0">
						Resend in {{ cooldown }}s
						</span>
						<span v-else>Resend email</span>
					</button>
				</div>
            </div>

            <div v-else>
                <h1>Create your account</h1>

                <div v-if="generalError" role="alert">
                    {{ generalError }}
                </div>

                <form ref="formRef" @submit.prevent="onSubmit">
                    <div>
                        <label for="username">Username</label>
                        <input
                            id="username"
                            name="username"
                            v-model="form.username"
                            type="text"
                            autocomplete="username"
                            :aria-invalid="!!serverErrors.username"
                            :aria-describedby="serverErrors.username ? 'username-error' : undefined"
                            @input="clearServerError('username')"
                        />
                        <span
                            v-if="serverErrors.username"
                            id="username-error"
                            role="alert"
                        >
                            {{ serverErrors.username?.[0] }}
                        </span>
                    </div>

                    <div>
                        <label for="email">Email</label>
                        <input
                            id="email"
                            name="email"
                            v-model="form.email"
                            type="email"
                            autocomplete="email"
                            :aria-invalid="!!serverErrors.email"
                            :aria-describedby="serverErrors.email ? 'email-error' : undefined"
                            @input="clearServerError('email')"
                        />
                        <span
                            v-if="serverErrors.email"
                            id="email-error"
                            role="alert"
                        >
                            {{ serverErrors.email?.[0] }}
                        </span>
                    </div>


				    <div v-if="hasLanguagesError" class="alert alert-warning" role="alert">
				        <span>Could not load the languages.</span>
				
				        <button type="button" @click="languagesStore.load()">
				            Retry
				        </button>
				    </div>

					<div>
				        <label for="lang-ui">Interface language</label>
				        <select
				            id="lang-ui"
				            name="lang-ui"
				            v-model="form.lang_ui"
				            :disabled="isLoadingLanguages"
				            :aria-invalid="!!serverErrors.lang_ui"
				            :aria-describedby="serverErrors.lang_ui ? 'lang-ui-error' : undefined"
				            @update:model-value="clearServerError('lang_ui')"
                        >			
				            <option value="" disabled>Select a language</option>
				
				            <option
				                v-for="language in uiLanguages"
				                :key="language.code"
				                :value="language.code"
                            >				
				                {{ language.name }}
				            </option>
				        </select>
				
				        <span v-if="serverErrors.lang_ui" id="lang-ui-error" role="alert">
				            {{ serverErrors.lang_ui?.[0] }}
				        </span>
				    </div>

                    <div>
                        <label for="password">Password</label>
                        <div>
                            <input
                                id="password"
                                name="password"
                                v-model="form.password"
                                :type="showPassword ? 'text' : 'password'"
                                autocomplete="new-password"
                                :aria-invalid="!!serverErrors.password"
                                :aria-describedby="
									serverErrors.password ? 'password-error' : undefined
								"
                                @input="onPasswordInput"
                            />
                            <button
                                type="button"
                                :aria-label="showPassword ? 'Hide password' : 'Show password'"
                                :aria-pressed="showPassword"
                                @click="showPassword = !showPassword"
                            >
                                {{ showPassword ? 'Hide' : 'Show' }}
                            </button>
                        </div>
                        <span v-if="serverErrors.password" id="password-error" role="alert">
                            {{ serverErrors.password?.[0] }}
                        </span>
                    </div>

                    <div>
                        <label for="password-confirm">Confirm password</label>
                        <input
						    id="password-confirm"
						    v-model="form.password_confirm"
						    :type="showPassword ? 'text' : 'password'"
						    autocomplete="new-password"
						    :aria-invalid="!!serverErrors.password_confirm || passwordMismatch"
						    :aria-describedby="
						        serverErrors.password_confirm
						            ? 'password-confirm-error'
						            : passwordMismatch
						              ? 'password-mismatch-error'
						              : undefined
						    "
						    @input="clearServerError('password_confirm')"
						/>
						<span v-if="serverErrors.password_confirm" id="password-confirm-error" role="alert">
						    {{ serverErrors.password_confirm?.[0] }}
						</span>
						<span v-else-if="passwordMismatch" id="password-mismatch-error" role="alert">
						    Passwords do not match.
						</span>
                    </div>

                    <div>
                        <input
                            id="accepted-terms"
                            name="accepted-terms"
                            v-model="form.accepted_terms"
                            type="checkbox"
                            autocomplete="off"
                            :aria-invalid="!!serverErrors.accepted_terms"
                            @change="clearServerError('accepted_terms')"
                        />
                        <label for="accepted-terms">
                            I accept the
                            <RouterLink :to="{ name: 'Terms' }" target="_blank">
                                Terms of Use
                            </RouterLink>
                        </label>
                        <span v-if="serverErrors.accepted_terms" role="alert">
                            {{ serverErrors.accepted_terms?.[0] }}
                        </span>
                    </div>

                    <button type="submit" :disabled="isSubmitting">
                        {{ isSubmitting ? 'Creating account...' : 'Create account' }}
                    </button>
                </form>

                <footer>
                    <p>
                        Already have an account?
                        <RouterLink :to="{ name: 'Login' }">
                            Log in
                        </RouterLink>
                    </p>
                </footer>
            </div>
        </section>
    </main>
    <!-- CreateAccountView - END -->
</template>
```

---
## 6) Integrating the SFC where the e-mail confirmed is shown:
- [x] 6.1) Create or edit the equivalent to this SFC, `/frontend/src/views/sys/EmailConfirmedView.vue`, working first its `<script>` layer:
```html
<script setup lang="ts">
import { onMounted, ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import axios from "axios";
import { accountsApi } from "@/api/accounts";

type Status = "loading" | "success" | "invalid" | "failed";

// Declarations:
const route = useRoute();
const router = useRouter();
const status = ref<Status>("loading");

onMounted(async () => {
    const { uid, token } = route.query;
    // Removes the token from the address bar and browser history:
    await router.replace({ query: {} });

    if (typeof uid !== "string" || typeof token !== "string") {
        status.value = "invalid";
        return;
    }
    try {
        await accountsApi.confirmEmail({ uid, token });
        status.value = "success";
    } catch (error) {
        status.value = axios.isAxiosError(error) && error.response?.status === 400 ? "invalid" : "failed";
        if (status.value === "failed") console.error("Email confirmation failed:", error);
    }
});
</script>
```
- [x] 6.2) Now, its `<template>` layer: 
```html
<template>
	<!-- EmailConfirmedView - START -->
    <main class="container">
        <section class="confirmation">
            <!-- Loading -->
            <div v-if="status === 'loading'" role="status" aria-label="Loading">
                <span class="spinner" aria-hidden="true"></span>
                <span>Confirming your email...</span>
            </div>

            <!-- Success -->
            <div v-else-if="status === 'success'" class="alert alert-success" role="status">
                <h2>Email confirmed!</h2>

                <p>Your account is active now.</p>

                <RouterLink :to="{ name: 'Login' }">
                    Log in
                </RouterLink>
            </div>

            <!-- Invalid link -->
            <div v-else-if="status === 'invalid'" class="alert alert-error" role="alert">
                <h2>Invalid link</h2>

                <p>This confirmation link is invalid, expired or already used.</p>
            </div>

            <!-- Unexpected error -->
            <div v-else class="alert alert-warning" role="alert">
                <h2>Something went wrong</h2>

                <p>We couldn't confirm your email right now. Please try the link again in a moment.</p>
            </div>
        </section>
    </main>
    <!-- EmailConfirmedView - END -->
</template>
```

---

Done.

---
## For your information, all of this but in the back-end:
- Using Django: [/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external.md)




