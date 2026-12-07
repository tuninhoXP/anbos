# Inbound inquiry workflow

Input: verified provider event referencing an inquiry about a trial class. Store normalized message and dedupe, publish message.received, create a durable task for Sofia. Sofia retrieves only this conversation and public class availability, then drafts a response. For unknown capacity, ask for details without promising a slot. Human approves exact draft; sending service rechecks consent and authorization. Persist delivery outcome, or unknown if provider response is ambiguous. Verify completion with message ID. Reflect on verified outcome and stage reusable lesson if warranted.

Failure: duplicate event creates no extra task; unverified customer cannot access private records; offline runtime leaves work queued; human takeover cancels agent send; opt-out blocks outbound.
