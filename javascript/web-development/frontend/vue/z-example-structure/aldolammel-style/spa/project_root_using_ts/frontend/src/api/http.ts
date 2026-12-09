// It's a dedicated Axios instance, avoiding to use across the app the global Axios config.
// Where Axios is needed, call this and http constant in replace the "import axios from 'axios';".
import axios from "axios";

export const http = axios.create({
    baseURL: import.meta.env.BASE_URL_FROM_BACKEND // Where the back-end's running currently!
    // Back-end session + CSRF (cookie-based auth):
    withCredentials: true,
    withXSRFToken: true,
    xsrfCookieName: "csrftoken",
    xsrfHeaderName: "X-CSRFToken",
});