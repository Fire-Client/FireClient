---
title: "Badge and presence API"
description: "Connect FireClient launcher, mod and server integrations to the public presence API, with request examples and error handling."
group: "Reference"
order: 22
---
FireClient's presence API lets compatible clients report a badge and lets integrations look up active players. The API supports the six badge styles used by the launcher: **Ember Flame**, **Solar Gold**, **Cyber Cyan**, **Emerald**, **Crimson**, and **Amethyst**.

![FireClient nametag badge and public API settings](assets/screenshots/presence.png)

## Connection settings

| Setting | Value |
| --- | --- |
| Base URL | `https://fireclient.org/wp-json/fireclient/v1` |
| Key header | `X-FireClient-Key` |
| Default public client key | `fc_pub_live_fireclient_2026_v2_9f4e2a8c1b7d` |
| Heartbeat expiry | 120 seconds |
| Maximum batch | 120 players |
| Maximum request body | 32 KiB |

Use the key configured by the site administrator. A rotated primary key or revoked integration key stops working. The default is a public compatibility key, not an account credential.

> **Presence is self-reported.** A shared public key does not prove Minecraft account ownership or an unmodified client. Do not use badges to grant permissions, rewards or trusted access.

## Check status

The live status endpoint was reachable and enabled when checked on **16 December 2026**. Availability can change; integrations should check it and handle failures.

```bash
curl --fail-with-body   -H "X-FireClient-Key: YOUR_PUBLIC_KEY"   "https://fireclient.org/wp-json/fireclient/v1/status"
```

A successful response includes `ok`, `api`, `enabled`, `online_players`, `ttl_seconds`, `badges`, `icon_url`, and `server_icon_url`. Check `api` equals `fireclient-presence-v1` and `enabled` is `true`; HTTP 200 alone is not enough to identify the service.

A request without a key can read public status. Supplying a key also tests that key. The response's `version` describes the site's configured launcher release, not the API protocol revision.

## Send a heartbeat

Send JSON to `POST /presence/heartbeat` with at least a valid `username` or `uuid`.

```json
{
  "username": "MuneebYT",
  "uuid": "0123456789abcdef0123456789abcdef",
  "server": "play.example.com",
  "badge": "ember",
  "loader": "fabric",
  "version": "2.3.2"
}
```

Use `Content-Type: application/json` and the key header. The UUID above is an example; use the player's actual UUID. Usernames accept 1–16 letters, digits or underscores. UUIDs accept either 32 hexadecimal characters or the canonical hyphenated form.

Badge IDs are `ember`, `gold`, `cyber`, `emerald`, `crimson`, and `amethyst`. A successful heartbeat returns:

```json
{"ok":true,"fireclient":true,"badge":"ember","expires_in":120}
```

Current clients send a heartbeat about every 45 seconds. Stop sending when the player disconnects. The server address is hashed before it is stored in the presence table.

## Look up players

For one player, send `GET /presence/check?player=USERNAME_OR_UUID` with the key header. An inactive player returns `fireclient: false` and `badge: null`.

For a group, send `POST /presence/batch`:

```json
{
  "players": [
    {"username": "MuneebYT", "uuid": "0123456789abcdef0123456789abcdef"},
    {"username": "StandardPlayer"}
  ]
}
```

The `active` object contains only matching unexpired records. Entries are keyed by normalized UUID and lowercase username:

```json
{
  "ok": true,
  "ttl": 45,
  "active": {
    "muneebyt": {"fireclient":true,"username":"MuneebYT","badge":"ember","loader":"fabric","version":"2.3.2"}
  }
}
```

This example shows one entry; a record with a UUID also has a UUID key. An empty result uses `"active": {}`. Lookups remain global so different aliases for the same game server can interoperate; the optional `server` field does not filter batch results.

## Clear presence

Send `POST /presence/leave` with the player's `uuid` or `username`:

```json
{"uuid":"0123456789abcdef0123456789abcdef"}
```

An optional `server` scopes removal to that server address. Older clients omit it and clear the matching player's global presence. A successful response is `{"ok":true}`. If no leave request arrives, the record expires after its last heartbeat.

## Handle errors and caching

| HTTP status | Meaning | Integration action |
| --- | --- | --- |
| 400 | Invalid player, key format or request fields | Correct the payload |
| 401 | Required key missing | Supply `X-FireClient-Key` |
| 403 | Invalid or revoked key | Update the integration's configured key |
| 413 | Request body too large | Send a smaller batch |
| 429 | Rate limit reached | Wait for `Retry-After`, then back off |
| 503 | API disabled or storage unavailable | Retry later; show an unavailable state |

Presence routes return `Cache-Control: no-store`. Do not serve them through a CDN rule that forces caching. Treat an error as **unknown availability**, not as a verified offline or non-FireClient player.

The current implementation uses fixed per-IP minute windows: 30 heartbeats, 60 batch queries, 90 single-player lookups, 30 leave requests, and 60 status checks. Clients sharing a public IP share these limits. Batch lookups and avoid polling every frame.

## Website administration

In WordPress, open **FireClient → Public API & Badges** to enable the API, copy the base URL, manage public integration keys and run **Test Public API**. If the route returns 404, install a theme build containing the presence module before configuring clients.
