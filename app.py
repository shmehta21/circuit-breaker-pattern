import time
import random
import pybreaker

# Simulate payments service
def call_payments_service(order_id):
    #Randomly fail to simulate downtime
    if random.choice([True, True, False]):
        raise Exception("Payments service unavailable!")
    return f"Payment successful for order {order_id}"

# Fallback method when payment fails
def fallback_payment(order_id, error):
    return f"Payment for order {order_id} queued for later. Reason : {error}"

# Define circuit breakers
circuit_breaker = pybreaker.CircuitBreaker(
    fail_max = 3,  # Trip after 3 failures
    reset_timeout = 5  # After 5s, go HALF-OPEN to test again

)

# Orders service
def place_order(order_id):
    # Print current state of the circuit breaker before the call
    print(f"[Order {order_id}] Circuit state BEFORE the call {circuit_breaker.current_state}")
    try:
        result = circuit_breaker.call(call_payments_service, order_id)
        print(result)
    except pybreaker.CircuitBreakerError:
        print(f"Circuit OPEN: Skipping payment for order {order_id}")
        print(fallback_payment(order_id, 'Circuit breaker OPEN'))
    except Exception as e:
        # Circuit still CLOSED or HALF-OPEN but call failed
        print(f"Payment failed for order {order_id}")
        print(fallback_payment(order_id, e))

    print(f"[Order {order_id}] Circuit state AFTER the call {circuit_breaker.current_state}")

for i in range(1, 15):
    place_order(i)
    time.sleep(1)


