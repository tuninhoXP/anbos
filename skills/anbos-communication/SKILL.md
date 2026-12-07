---
name: anbos-communication
description: "Integrate WhatsApp, Instagram, email, SMS, web chat and voice through a provider-neutral inbox owned by the business, with identity verification, consent, delivery states, templates, human handoff and governed agent replies. Use for omnichannel customer or team communication handled by agents and humans."
metadata:
  version: "0.3.0"
---
# anbos-communication

Customers talk to a business, not to a bot. The business owns the conversation; agents and humans are participants in it.

## Use when
- Connecting messaging channels, or letting agents answer customers or staff.
- Designing handoff between agent and human, templates, broadcasts or consent.

## Procedure
1. **Canonical model**: contact, channel identity (phone, IG id, email), conversation, message (direction, author principal, content, attachments), delivery state (`queued, sent, delivered, read, failed, unknown`), consent records.
2. **Adapters per provider** translate inbound webhooks and outbound sends to the canonical model. Official APIs preferred (WhatsApp Cloud API, Instagram Platform); unofficial ones only with explicit, recorded risk acceptance and lawful use.
3. **Ingress**: via [anbos-events](../anbos-events/SKILL.md) (signature, dedupe, persist before processing). Route by verified connection ownership.
4. **Identity**: a phone or name is a claim, not authentication. Bind channel identity to a customer record through verification (OTP, logged-in link) before revealing private data or acting on their account.
5. **Agent reply flow**: inbound → work item → agent reads conversation + allowed context → drafts reply → policy decides send (A3 allowlisted intents) or approval (A2) → send via adapter → record delivery.
6. **Human handoff**: explicit takeover button and agent-initiated escalation with summary; while a human owns the conversation, autonomous sends are blocked; handback is explicit.
7. **Consent and rules**: opt-in/opt-out per channel and purpose, quiet hours, platform windows (e.g. 24h session) and approved templates for proactive messages; no unsolicited bulk.
8. **Delivery uncertainty**: timeout after send → `unknown`; reconcile with provider before resending; never double-send payments links or confirmations.
9. **Disclosure and tone**: agent identifies as AI where expected; brand voice from context; no promises the business system cannot back (check capability results).
10. **Security**: never log session cookies, QR secrets or tokens; attachments scanned and stored with access control.

## Anti-patterns
Bot owning the WhatsApp number with no inbox for humans; acting on "I'm the owner of account X" without verification; blasting promotions; resending on timeout; agent answering prices from memory.

## Checks
Human-handoff, unknown-delivery, duplicate-event and identity-claim scenarios pass; opt-out honored across channels.

## Outputs
Conversation data model; adapter interface; reply/approval flow; handoff design; consent policy; template catalog.

## Composition
Agents from [anbos-workforce](../anbos-workforce/SKILL.md); approvals in [anbos-governance](../anbos-governance/SKILL.md); proactive campaigns as automations in [anbos-automation](../anbos-automation/SKILL.md).
