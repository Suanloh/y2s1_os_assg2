// Global Shared Variables and Synchronization Primitives
INITIALIZE available_seats = 3
INITIALIZE tickets_sold = 0
INITIALIZE seat_semaphore = CountingSemaphore(3)   // Tracks remaining seat capacity
INITIALIZE booking_mutex = MutexLock()           // Protects shared variables

FUNCTION book_ticket(customer_name):
    PRINT customer_name + " checking seat availability..."

    // Stage 1: Resource Capacity Control via Counting Semaphore
    IF seat_semaphore.TRY_ACQUIRE() == TRUE THEN
        PRINT customer_name + " reserved a seat slot! Processing payment..."
        
        // Simulate payment gateway / network processing latency
        SIMULATE_DELAY(0.1 seconds)

        // Stage 2: Critical Section Protection via Mutex Lock
        ACQUIRE(booking_mutex)
            available_seats = available_seats - 1
            tickets_sold = tickets_sold + 1
            PRINT customer_name + " BOOKING CONFIRMED! (Seats remaining: " + available_seats + ")"
        RELEASE(booking_mutex)

    ELSE
        // Semaphore value is 0; all seats have been claimed
        PRINT customer_name + " SOLD OUT! No seats available."
    END IF
END FUNCTION

MAIN:
    CREATE 6 concurrent customer threads (Customer-1 to Customer-6)
    START all threads simultaneously
    JOIN all threads until completion
    DISPLAY final tickets_sold and available_seats
END MAIN
