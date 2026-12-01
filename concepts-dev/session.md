#### Dev concepts
# Session

---

Sessions give web applications "memory."

In web development, a session is a way to persist state and user-specific data across multiple HTTP requests from the same client (usually a browser). Because HTTP is stateless by nature (meaning the server treats each request independently and does not automatically remember who made the previous one) sessions give web applications "memory".

---
## How a Session Works:

1. **Initial Request:** A client visits a web app for the first time.
2. **Session Creation:** The server creates a session record (in memory, a database, Redis, etc) and generates a unique, unpredictable *session ID*.
3. **ID Exchange:** The server sends that *session ID* to the client—typically inside a `Set-Cookie` HTTP response header (often marked `HttpOnly`, `Secure`, and `SameSite`).
4. **Subsequent Requests:** On following requests, the browser automatically includes the session cookie. The server reads the ID, looks up the matching session data, and restores context (such as who is logged in or temporary UI preferences).
5. **Expiration / Destruction:** The session ends when it times out (inactivity or max lifetime), when the user logs out, or when the server invalidates it.

