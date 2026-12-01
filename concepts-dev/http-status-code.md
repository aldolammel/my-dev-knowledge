#### Dev concepts
# HTTP status code

---

An *HTTP status code* is a three-digit number returned by a web server in response to a client's HTTP request, indicating whether the request succeeded, was redirected, or encountered a client or server error:

- **2xx (Success):** The request succeeded (e.g., `200` OK, `201` Created, `204` No Content).
- **3xx (Redirection):** Further action is needed to complete the request (e.g., `301` Moved Permanently, `302` Found).
- **4xx (Client Error):** The request contains bad syntax, invalid/missing data, or lacks authentication/permission (e.g., `400` Bad Request, `401` Unauthorized, `403` Forbidden, `404` Not Found).
	- **`400` (Bad Request):** The server could not process the request due to invalid syntax, malformed input, missing/invalid fields, or failed validation/token/password checks.
	- **`401` (Unauthorized):** Authentication is missing, invalid, or expired (e.g., no active session or wrong credentials).
	- **`403` (Forbidden):** The server understood the request, but refuses to authorize it (e.g., CSRF token failure or insufficient permissions).
- **5xx (Server Error):** The server failed to fulfill a valid request (e.g., `500` Internal Server Error, `502` Bad Gateway, `503` Service Unavailable).

---
## Visualizing the status code feedbacks:
Depending on whether you're debugging as a developer or viewing user-facing messages in the app, you can see them easily in your web browser:

- **Browser Developer Tools (Network Tab):** Open DevTools (`F12` or `Ctrl+Shift+I` / `Cmd+Option+I`) and go to the *Network* tab. Clicking any request shows the HTTP status code in the *Status* column and the server's feedback message inside the *Response* or *Preview* tab.

---
