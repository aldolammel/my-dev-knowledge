#### API
# Defining a strategy (THIS ROADMAP IS WIP)

---
## X) API [data direction](/api/data-direction.md):
- 1A) Serialization / Outbound / World can Read-only.
- 1B) Deserialization / Inbound / World can Write-only.
- 1C) Bidirectional / World can read and write.
## X) What sensitive level:
Considering an API is easily exposed worldwide, answer yourself "*What portion of the total data is sensitive*":
- XA) Nothing, all data is public.
- XB) Small portion, once only a few fields cannot be public.
- XC) Everything, because the whole data is private/sensitive/confidential, then it cannot be public at all.

For XA scenario:
- It's the easier one possible. It doesn't demand any kind of authentication.

For XB and XC scenarios, you need pay more attention:
- For XC, the API must be accessible ONLY under authentication and, depends the case, just under a specific user authenticated.
- For XB, you should split the API in 2 pieces, where one is the public version, and the another, bringing only the sensitive data, as private.
## X) Endpoints:
What locations with this API that accepts requests and send back responses.
- where/endpoint-name-to-see-all-content (GET)
- where/endpoint-name-to-add-specific-content (POST)
- where/endpoint-name-to-see-specific-content (GET)
- where/endpoint-name-to-update-specific-content (PUT)
- where/endpoint-name-to-delete-specific-content (DELETE)
## X) Resources:
What resources you want to provide with this API.