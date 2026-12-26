# Recipe app service boundaries

| Component | Owns | Responsibilities |
| --- | --- | --- |
| Users (5001) | Accounts, password hashes, sessions, refresh tokens | Register users, verify passwords, issue signed tokens and revoke sessions. |
| Recipes | Recipes, owner IDs and likes | Validate recipe data and enforce ownership on writes. |
| Gateway (5003) | No persistent business data | Route requests and combine service responses. |

## Data and identity

Create users.db with the Users service's own migrations. Keep the recipe owner ID indexed. Remove the foreign key to users.id and the ORM relationship across databases. For new recipes, derive owner_id from the verified token subject. For edits and deletes, compare the stored owner ID with that subject using a consistent ID type.

## Contract checks

Before extraction, capture status codes and JSON fields for successful registration, duplicate registration, valid login and invalid credentials. Repeat through the gateway after extraction. Compare token fields by type and validity because token values change. Verify that missing credentials yield 401 and that an authenticated non-owner cannot change someone else's recipe.

## Running this local demonstration

Use a fresh Python virtual environment. Run these commands from the extracted folder, one at a time.

```sh
python3 -m pip install -r requirements.txt -r services/gateway/requirements.txt
bash check.sh
bash demo.sh
bash limit.sh
```

The scripts generate temporary credentials and stop their local servers on exit. The demo uses a single in-memory account and an empty recipe list. Database migrations and full account management above describe the design, not the demo implementation.

The gateway calls both services concurrently with a two-second limit per call. If Recipes stops, the profile remains available and the response marks recipes as missing. Login allows ten requests per minute per IP in one gateway process. The eleventh returned 429 during testing.

Of six original README checks, none worked unchanged. Login now takes email and the recipe list moved inside GET /me. Registration and all three favorites operations are absent. Existing clients would need compatibility routes before a production migration.
