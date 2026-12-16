import threading
import time

# Shared Resources
available_seats = 3 #we hard code the number of availabe_seats and total customer, assume customer must more than seats
tickets_sold = 0

TOTAL_CUSTOMERS = 6
INITIAL_SEATS = 3

#ONLY for clean console output, this is just for readible purpose used in the simulation
print_lock = threading.Lock()
def log(message):
    with print_lock:
        print(message, flush=True)


def book_without_sync(customer_name):
    global available_seats, tickets_sold
    log(f"  [{customer_name}] Checking seat availability...")

    # --- CRITICAL SECTION START (UNPROTECTED) ---
    if available_seats > 0:
        log(f"  [{customer_name}] Seat found! Processing payment...")

        # Simulate network/CPU delay
        time.sleep(0.1)

        # Update shared resources without any lock
        available_seats -= 1
        tickets_sold += 1

        log(
            f"  [{customer_name}] BOOKING CONFIRMED! "
            f"(Seats remaining: {available_seats})"
        )
    else:
        log(f"  [{customer_name}] SOLD OUT! No seats available.")

    # --- CRITICAL SECTION END ---

if __name__ == "__main__":

    print("\n" + "=" * 65)
    print("              ONLINE TICKET BOOKING SYSTEM")
    print("=" * 65)

    print("\n  SIMULATION CONFIGURATION")
    print("  " + "-" * 45)
    print(f"  Available Seats       : {INITIAL_SEATS}")
    print(f"  Total Customers       : {TOTAL_CUSTOMERS}")
    print("  Synchronization       : NONE")
    print("  Thread Management     : Concurrent Execution")

    print("\n" + "-" * 65)
    print("                    BOOKING ACTIVITY")
    print("-" * 65)

    threads = []

    for i in range(1, TOTAL_CUSTOMERS + 1):
        t = threading.Thread(
            target=book_without_sync,
            args=(f"Customer-{i}",)
        )
        threads.append(t)

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    # Booking Summary
    print("\n" + "=" * 65)
    print("                     BOOKING SUMMARY")
    print("=" * 65)

    print(f"\n  {'METRIC':<28} {'EXPECTED':<15} {'ACTUAL'}")
    print("  " + "-" * 58)

    print(f"  {'Tickets Sold':<28} {INITIAL_SEATS:<15} {tickets_sold}")
    print(f"  {'Remaining Seats':<28} {0:<15} {available_seats}")

    print("\n" + "-" * 65)

    if tickets_sold > INITIAL_SEATS:
        print("  RESULT: RACE CONDITION DETECTED!")
    elif tickets_sold == INITIAL_SEATS:
        print("  RESULT: EXPECTED BOOKING COUNT ACHIEVED.")
    else:
        print("  RESULT: UNEXPECTED BOOKING RESULT.")

    print("=" * 65)
    print("                 SIMULATION COMPLETED")
    print("=" * 65 + "\n")
