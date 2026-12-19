import threading
import time

# Shared Resources
available_seats = 3
tickets_sold = 0

TOTAL_CUSTOMERS = 6
INITIAL_SEATS = 3

# ---------------------------------------------------------------------
# SYNCHRONIZATION MECHANISMS (Aligned with Section 2.0 Algorithm Design)
# 1. Counting Semaphore (seat_semaphore = 3):
#    Prevents Data Inconsistency / Overbooking by strictly limiting
#    admission to the 3 available seats. Once claimed, the semaphore
#    is NOT released because a sold seat cannot be resold.
# 2. Mutex Lock (booking_mutex):
#    Prevents Race Conditions (lost updates) inside the Critical Section
#    so only one admitted thread updates available_seats and tickets_sold
#    at a time.
# ---------------------------------------------------------------------
seat_semaphore = threading.Semaphore(INITIAL_SEATS)
booking_mutex = threading.Lock()

# ONLY for clean console output (not used for booking synchronization)
print_lock = threading.Lock()
def log(message):
    with print_lock:
        print(message, flush=True)


def book_with_sync(customer_name):
    global available_seats, tickets_sold
    log(f"  [{customer_name}] Checking seat availability...")

    # Stage 1: Data Inconsistency (Overbooking) Control via Counting Semaphore
    # blocking=False turns extra customers away immediately when count == 0
    if seat_semaphore.acquire(blocking=False):
        log(f"  [{customer_name}] Seat found! Processing payment...")

        # Simulate network/payment processing delay
        time.sleep(0.1)

        # Stage 2: Race Condition Control via Mutex Lock
        # --- CRITICAL SECTION START (PROTECTED) ---
        with booking_mutex:
            available_seats -= 1
            tickets_sold += 1

            log(
                f"  [{customer_name}] BOOKING CONFIRMED! "
                f"(Seats remaining: {available_seats})"
            )
        # --- CRITICAL SECTION END ---
        # Semaphore is intentionally NOT released (seat is permanently sold)
    else:
        # Semaphore counter is 0; all seats have already been claimed
        log(f"  [{customer_name}] SOLD OUT! No seats available.")


if __name__ == "__main__":

    print("\n" + "=" * 65)
    print("              ONLINE TICKET BOOKING SYSTEM")
    print("=" * 65)

    print("\n  SIMULATION CONFIGURATION")
    print("  " + "-" * 45)
    print(f"  Available Seats       : {INITIAL_SEATS}")
    print(f"  Total Customers       : {TOTAL_CUSTOMERS}")
    print("  Synchronization       : Counting Semaphore + Mutex Lock")
    print("  Thread Management     : Concurrent Execution")

    print("\n" + "-" * 65)
    print("                    BOOKING ACTIVITY")
    print("-" * 65)

    threads = []

    for i in range(1, TOTAL_CUSTOMERS + 1):
        t = threading.Thread(
            target=book_with_sync,
            args=(f"Customer-{i}",)
        )
        threads.append(t)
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

    print("\n  Booking Protection    : ENABLED")
    print("  Critical Section      : PROTECTED")
    print("=" * 65)
    print("                 SIMULATION COMPLETED")
    print("=" * 65 + "\n")