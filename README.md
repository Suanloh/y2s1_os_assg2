# Y2S1 Operating Systems Assignment 2 – Concurrent Processing and Synchronization
### Scenario Chosen: Online Ticket Booking System (OTS)
>By Group 7 (KONG ZI XUAN, LIM ZHI BING, GONG MING EN, WAY JING WEI
## 1. Project Overview


In a real-world ticket booking platform, multiple customers may attempt to purchase tickets at the same time. When the system does not properly manage concurrent access, it can lead to race conditions, inconsistent data, and overbooking.

This is a  Python-based simulated **Online Ticket Booking System (OTS)** to demonstrate how multiple customers access and book limited resources concurrently.

This project demonstrates two scenarios using two different approaches to concurrent processing:

1. **Unsynchronized_OTS:** Allows multiple customer threads to access and modify shared resources without booking synchronization.
2. **Synchronized_OTS:** Uses a Counting Semaphore and Mutex Lock to control access to available seats and protect shared data.


## 2. Simulation Configuration

Both scenarios use the same initial configuration to ensure a fair comparison.

| Configuration | Value |
|---|---:|
| Total Customers | 6 |
| Initial Available Seats | 3 |
| Initial Tickets Sold | 0 |
| Concurrency Model | Multithreading |
| Simulated Processing Delay | 0.1 seconds |

### Shared Resources

The system uses two shared variables:

- `available_seats`: Stores the number of remaining seats.
- `tickets_sold`: Tracks the total number of successfully booked tickets.

Since all customer threads access these variables, proper resource management is necessary to prevent inconsistent results.

## 3. The Unsynchronized OTS

**File:** `unsynchronized_OTS.py`

The unsynchronized implementation allows all six customer threads to execute the booking function concurrently without using a synchronization mechanism to protect the booking operation.

Each customer performs the following steps:

1. Check whether `available_seats > 0`.
2. If seats are available, simulate payment processing using a 0.1-second delay.
3. Decrease `available_seats` by one.
4. Increase `tickets_sold` by one.
5. Display the booking result.

If no seats are available when a customer checks, the customer receives a SOLD OUT message.

### 3.2 Problems Without Synchronization

The main problem is **Race Condition**. A race condition occurs when multiple threads access and modify shared data concurrently, causing the final result to depend on the timing and execution order of the threads. For example, the system initially has only 3 available seats. However, several customer threads may check the seat availability before any of them updates the shared variable.
This can happen because the system includes a simulated processing delay between checking availability and updating the seat count.

**Example of a possible race condition:**

| Step | Customer | Action | Available Seats |
|---|---|---|---:|
| 1 | Customer-1 | Checks availability | 3 |
| 2 | Customer-2 | Checks availability | 3 |
| 3 | Customer-3 | Checks availability | 3 |
| 4 | Customer-4 | Checks availability | 3 |
| 5 | Customer-5 | Checks availability | 3 |
| 6 | Customer-6 | Checks availability | 3 |
| 7 | Multiple customers | Update booking data | May become negative |

All six customers may pass the availability check even though only three seats exist.

This creates the following problems:

- **Data Inconsistency (Overbooking):** More tickets may be confirmed than the actual number of available seats.
- **Race Conditions:** Multiple threads access and modify shared variables without proper protection.

>The use of `print_lock` only prevents console messages from overlapping. It does not prevent race conditions in the booking process.

## 4. Synchronized OTS

**File:** `synchronized_OTS.py`

The synchronized implementation introduces two synchronization mechanisms to handle 2 different situation (Overbooking and Critical Section Protection):

1. **Counting Semaphore (`seat_semaphore`)**
2. **Mutex Lock (`booking_mutex`)**

Each mechanism has a different responsibility.

#### A. Counting Semaphore – Preventing Overbooking

The Counting Semaphore is initialized with a value of 3, representing the three available seats.

When a customer attempts to book a ticket:

- If the semaphore can be acquired, the customer successfully claims one available seat slot.
- The semaphore count decreases by one.
- If the semaphore reaches zero, additional customers cannot acquire a seat and receive a SOLD OUT message.

The implementation uses `acquire(blocking=False)`, meaning customers who cannot acquire a seat are rejected immediately instead of waiting. The semaphore is intentionally not released after a successful booking because a sold seat is no longer available for another customer.

#### B. Mutex Lock – Protecting the Critical Section

The Mutex Lock (`booking_mutex`) protects the critical section where shared booking variables are modified.

The critical section contains:

```python
with booking_mutex:
    available_seats -= 1
    tickets_sold += 1
```

Only **one** thread can execute this protected section at a time.
Other threads must wait until the current thread releases the lock. This prevents simultaneous updates from interfering with each other and protects the consistency of the shared variables.

### 4.2 What Synchronization Does

The synchronized implementation addresses the problems found in the unsynchronized scenario.

| Problem Without Synchronization | Synchronization Solution |
|---|---|
| Multiple customers claim the same limited seat capacity | Counting Semaphore limits successful seat claims to 3 |
| Multiple threads update shared variables simultaneously | Mutex Lock protects the critical section |
| Possible overbooking | Only 3 customers can acquire a seat |
| Inconsistent booking records | Shared variables are updated one thread at a time |
| Uncontrolled access to shared resources | Synchronization mechanisms manage concurrent access |

### 4.3 Expected Result

After all six customer threads finish execution:

| Metric | Expected Result |
|---|---:|
| Initial Available Seats | 3 |
| Total Customers | 6 |
| Successful Bookings | 3 |
| Remaining Seats | 0 |
| Rejected Customers | 3 |

The order of successful customers may vary because the threads execute concurrently. However, the total number of successful bookings should remain limited to three.

## 5. Comparison Between Both Scenarios

| Feature | Unsynchronized OTS | Synchronized OTS |
|---|---|---|
| Multithreading | Yes | Yes |
| Shared Resources | Yes | Yes |
| Counting Semaphore | No | Yes |
| Mutex Lock | No | Yes |
| Critical Section Protection | No | Yes |
| Race Condition Risk | Present | Controlled |
| Overbooking Risk | Present | Prevented by the semaphore |
| Booking Limit | Not guaranteed | Maximum 3 bookings |

## 6. Synchronized OTS Design Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Initialize Shared Resources]
    B --> C[Create 6 Customer Threads]
    C --> D[Customer Checks Seat Availability]
    D --> E{Acquire Counting Semaphore?}

    E -->|No| F[Display SOLD OUT]
    F --> K[Customer Thread Ends]

    E -->|Yes| G[Process Payment - 0.1s Delay]
    G --> H[Acquire Mutex Lock]

    H --> I["CRITICAL SECTION<br/>available_seats -= 1<br/>tickets_sold += 1"]

    I --> J[Release Mutex Lock]
    J --> L[Display BOOKING CONFIRMED]
    L --> K

    K --> M[Wait for All Threads - join]
    M --> N[Display Booking Summary]
    N --> O([End])

    style A fill:#d1fae5,stroke:#059669,color:#000
    style O fill:#d1fae5,stroke:#059669,color:#000
    style I fill:#dbeafe,stroke:#2563eb,color:#000
    style F fill:#fee2e2,stroke:#dc2626,color:#000
```


## 8. How to Run the Project

### Requirements

- Python 3.x
- No external libraries required.

The project uses Python's built-in `threading` and `time` modules.

### Run Unsynchronized OTS

```bash
python unsynchronized_OTS.py
```

### Run Synchronized OTS

```bash
python synchronized_OTS.py
```

Run both programs separately to compare their outputs.

## Declaration
This is just an Operating Systemm Assignment 2 Part A for Universiti Sains Malaysia, from GROUP 7 in Y1S2 2026/2027. All content is provided for educational purposes.
