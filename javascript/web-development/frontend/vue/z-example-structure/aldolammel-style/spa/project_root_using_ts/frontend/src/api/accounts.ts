// API layer encapsulation: Centralizes authentication endpoint paths and TypeScript request/response types (LoginPayload, User) so Pinia stores or components don't hardcode URLs or raw HTTP calls.

import { http } from "@/api/http";  // Dont use `import axios from "axios"` if you're working with a dedicated instance (http.ts) ;)!
import type { LoginPayload, User } from "@/types/auth";
import { ???????_API_BASE_PATH } from "@/consts";

export const authApi = {};