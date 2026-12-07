#### JavaScript > Front-end > Vue > Developing > Integration
# Registration form

---
## Before:
- Assuming you complete the authentication integration: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

---
## 1) Declare the feature types:
- [ ] In the existing `/frontend/src/types/auth.ts` file, add this, based on the correct form fields you need:
```ts
//...

export interface RegisterPayload {
    username: string;
    email: string;
    lang_ui: string;
    lang_writing: string;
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
- [ ] In the existing `/frontend/src/api/auth.ts`, add this snippet inside `authApi`, and add `RegisterPayload` and `ConfirmEmailPayload` to the type import:
```ts
import type { ..., RegisterPayload, ConfirmEmailPayload } from "@/types/auth";

export const authApi = {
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
## 3) Create a reusable function to print out the form feedbacks (registration, login, etc):
- [ ] Create the `/frontend/src/utils/errors.ts` file:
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

---
## 4) (If applicable / Optional) Creating drop-down menu for those fields that require it:
Case your form demands this kind of field, this solution if dynamic, so expect the languages coming from another API.

- [ ] 4.1) Ask the back-end team the language contract for this API. Below, I will follow a pattern where the language comes from another Django sub-app:

- [ ] 4.2) In `/frontend/src/consts.ts`, add it:
```ts
export const ANOTHERSUBAPPNAME_API_BASE_PATH = "api/<anothersubappname>/";  // <----- RENAME HERE!
export const DEFAULT_LANGUAGE = "en";  // Make sure this code is correct with the default language for the front-end UI!
```

- [ ] 4.3) In `/frontend/src/types/<anothersubappname>.ts`:
```ts
export interface Language {
    name: string;
    code: string;
    supported_ui: boolean;
}
```

- [ ] 4.4) In `/frontend/src/api/<anothersubappname>.ts`:
```ts
import { http } from "@/api/http";
import type { Language } from "@/types/<anothersubappname>";  // <----- RENAME HERE!
import { ANOTHERSUBAPPNAME_API_BASE_PATH } from "@/consts";  // <----- RENAME HERE!

export const anotherSubAppNameApi = {  // <----- RENAME HERE!
    async languages(): Promise<Language[]> {
        const { data } = await http.get<Language[]>(`${ANOTHERSUBAPPNAME_API_BASE_PATH}languages/`);  // <----- RENAME HERE!
        return data;
    },
};
```

- [ ] 4.5) In `/frontend/src/stores/languages.ts`:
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
- [ ] 5.1) Create or edit the equivalent to this SFC, `/frontend/src/views/public/CreateAccountView.vue`, working first its `<script>` layer:
```html
<script setup lang="ts">
import { reactive, ref, onMounted, onBeforeUnmount } from "vue";
import { storeToRefs } from "pinia";
import { authApi } from "@/api/auth";
import { useLanguagesStore } from "@/stores/languages";
import { DEFAULT_LANGUAGE } from "@/consts";
import { extractFieldErrors, isThrottledError, type FieldErrors } from "@/utils/errors";
import type { RegisterPayload } from "@/types/auth";

const formRef = ref();
const confirmRef = ref();
const isSubmitting = ref(false);
const isSubmitted = ref(false);
const showPassword = ref(false);
const generalError = ref("");
const RESEND_COOLDOWN_SECONDS = 300;  // This is dubplicated with back-end (/apps/accounts/views.py)
const isResending = ref(false);
const resendFeedback = ref<{ type: "success" | "error"; text: string } | null>(null);
const cooldown = ref(0);
let cooldownTimer: ReturnType<typeof setInterval> | undefined;

function startCooldown(): void {
    clearInterval(cooldownTimer);
    cooldown.value = RESEND_COOLDOWN_SECONDS;
    cooldownTimer = setInterval(() => {
        cooldown.value -= 1;
        if (cooldown.value <= 0) clearInterval(cooldownTimer);
    }, 1000);
}

async function onResend(): Promise<void> {
    isResending.value = true;
    resendFeedback.value = null;
    try {
        await authApi.resendConfirmation(form.email.trim());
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
onBeforeUnmount(() => clearInterval(cooldownTimer));

const languagesStore = useLanguagesStore();
const { uiLanguages, writingLanguages, isLoading: isLoadingLanguages, hasError: hasLanguagesError } = storeToRefs(languagesStore);
onMounted(() => languagesStore.load());

// The form state has the same shape as the API payload, so no field mapping is needed:
const form = reactive<RegisterPayload>({
    username: "",
    email: "",
    lang_ui: DEFAULT_LANGUAGE,
    lang_writing: DEFAULT_LANGUAGE,
    password: "",
    password_confirm: "",
    accepted_terms: false,
});

const serverErrors = ref<FieldErrors<RegisterPayload>>({});

// Client-side rules are only a UX shortcut. Django's validators remain the authority
// (similarity to username/email, common passwords, etc. are checked only server-side).
const rules = {
    required: (v: string) => !!v?.trim() || "This field is required.",
    usernameMaxLength: (v: string) => v.length <= 150 || "Use 150 characters or fewer.",
    usernamePattern: (v: string) =>
        /^[\p{L}\p{N}_.@+-]+$/u.test(v) || "Use only letters, digits and @/./+/-/_ characters.",
    email: (v: string) => /^\S+@\S+\.\S+$/.test(v) || "Enter a valid email address.",
    minLength: (v: string) => v.length >= 8 || "Use at least 8 characters.",
    notNumericOnly: (v: string) => !/^\d+$/.test(v) || "Password can't be entirely numeric.",
    passwordMatch: (v: string) => v === form.password || "Passwords do not match.",
    acceptedTerms: (v: boolean) => v || "You must accept the Terms of Use.",
};

function clearServerError(field: keyof RegisterPayload): void {
    delete serverErrors.value[field];
}

function onPasswordInput(): void {
    clearServerError("password");
    // Re-validate the confirmation only if the user already typed something in it:
    if (form.password_confirm) confirmRef.value?.validate();
}

async function onSubmit(): Promise<void> {
    if (passwordMismatch.value) return;

    isSubmitting.value = true;
    generalError.value = "";
    serverErrors.value = {};
    try {
        await authApi.register({
            ...form,
            username: form.username.trim(),
            email: form.email.trim(),
        });
        isSubmitted.value = true;
        startCooldown();  // <----- NEW: an email was just sent, so the resend button starts locked.
    } catch (error) {
        const fieldErrors = extractFieldErrors<RegisterPayload>(error);
        if (fieldErrors) {
            serverErrors.value = fieldErrors;
        } else {
            generalError.value = "Something went wrong. Please try again.";
            console.error("Registration failed:", error);
        }
    } finally {
        isSubmitting.value = false;
    }
}
</script>
```
- [ ] 5.2) Now, its `<template>` layer: 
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
                            {{ serverErrors.username }}
                        </span>
                    </div>

                    <div>
                        <label for="email">Email</label>
                        <input
                            id="email"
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
                            {{ serverErrors.email }}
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
				            v-model="form.lang_ui"
				            :disabled="isLoadingLanguages"
				            :aria-invalid="!!serverErrors.lang_ui"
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
				
				        <span v-if="serverErrors.lang_ui" role="alert">
				            {{ serverErrors.lang_ui }}
				        </span>
				    </div>

					<div>
				        <label for="lang-writing">Procedures writing language</label>
				
				        <select
				            id="lang-writing"
				            v-model="form.lang_writing"
				            :disabled="isLoadingLanguages"
				            :aria-invalid="!!serverErrors.lang_writing"
				            @update:model-value="clearServerError('lang_writing')"
                        >						
				            <option value="" disabled>Select a language</option>
				
				            <option
				                v-for="language in writingLanguages"
				                :key="language.code"
				                :value="language.code"
                            >				
				                {{ language.name }}
				            </option>
				        </select>
				
				        <span v-if="serverErrors.lang_writing" role="alert">
				            {{ serverErrors.lang_writing }}
				        </span>
				    </div>

                    <div>
                        <label for="password">Password</label>
                        <div>
                            <input
                                id="password"
                                v-model="form.password"
                                :type="showPassword ? 'text' : 'password'"
                                autocomplete="new-password"
                                :aria-invalid="!!serverErrors.password"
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
                        <span v-if="serverErrors.password" role="alert">
                            {{ serverErrors.password }}
                        </span>
                    </div>

                    <div>
                        <label for="password-confirm">Confirm password</label>
                        <input
                            id="password-confirm"
                            ref="confirmRef"
                            v-model="form.password_confirm"
                            :type="showPassword ? 'text' : 'password'"
                            autocomplete="new-password"
                            :aria-invalid="!!serverErrors.password_confirm"
                            @input="clearServerError('password_confirm')"
                        />
                        <span v-if="serverErrors.password_confirm" role="alert">
                            {{ serverErrors.password_confirm }}
                        </span>
                    </div>

                    <div>
                        <input
                            id="accepted-terms"
                            v-model="form.accepted_terms"
                            type="checkbox"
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
                            {{ serverErrors.accepted_terms }}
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
- [ ] 6.1) Create or edit the equivalent to this SFC, `/frontend/src/views/sys/EmailConfirmedView.vue`, working first its `<script>` layer:
```html
<script setup lang="ts">
import { onMounted, ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import axios from "axios";
import { authApi } from "@/api/auth";

type Status = "loading" | "success" | "invalid" | "failed";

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
        await authApi.confirmEmail({ uid, token });
        status.value = "success";
    } catch (error) {
        status.value = axios.isAxiosError(error) && error.response?.status === 400 ? "invalid" : "failed";
        if (status.value === "failed") console.error("Email confirmation failed:", error);
    }
});
</script>
```
- [ ] 6.2) Now, its `<template>` layer: 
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




