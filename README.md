# Circuit Breaker Pattern

When multiple microservices depend on each other (e.g., Orders → Payments) in this example, a failure in one can cascade into the others:

If Payments service is slow or down, the Orders service keeps calling it.

This causes thread/connection pool exhaustion, retry storms, and eventually the Orders service itself crashes.

Now, instead of one service failing, the whole system goes down → cascading failure

# The Circuit Breaker Pattern protects us from this by acting like an electric fuse:

Closed (normal state): Calls flow normally.

Open (failure state): After N failures, the breaker “opens” and blocks further calls → fails fast instead of wasting resources.

Half-Open (trial state): After a timeout, it lets a few test calls through to check if Payments has recovered. If successful → back to Closed.
