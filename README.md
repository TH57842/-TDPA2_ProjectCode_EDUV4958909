SafeRoute: Incident Dispatch and Vehicle Lookup (Python)

A Python project built for a fictional emergency-services company, SafeRoute. It focuses on choosing the right data structure for each requirement: a priority queue for dispatching incidents, a hash table for looking up vehicles, and a hash table and binary search tree for indexing suburbs.

Built in Python 3 with no external libraries. Completed as part of my BSc Information Technology (Software Engineering) at Eduvos, Year 2, Semester 2- Module Data structures and algorithms in Python[Summative project].

What it does
1. Incident dispatch (priority queue)
Incidents are logged as CRITICAL or ROUTINE.
Critical incidents are always dispatched before routine ones.
Incidents of the same priority are dispatched in the order they arrived (first in, first out).
Built as a min-heap that stores (priority, arrival number, description). The arrival number breaks ties between incidents of equal priority, which keeps them in order.
2. Vehicle and crew lookup (hash table)
Vehicle records (type, status, crew, location) are stored under their fleet number, for example AMB-300.
Built as a hash table with separate chaining. It resizes automatically when it gets more than half full.

3. Error handling
Three situations are detected and handled:

Dispatching when no incidents are waiting raises a custom Empty exception.
Looking up a fleet number that doesn't exist raises a KeyError with a clear message.
Adding an incident with a missing or invalid priority raises a ValueError, and the queue is left unchanged.

4. Testing
Five test cases cover normal operation and failure conditions. Each one prints what was tested, the expected result, the actual result and PASS or FAIL:

Retrieving a vehicle by fleet number
Dispatching from an empty queue
Rejecting missing and invalid priorities
Looking up a fleet number that doesn't exist
Critical incidents dispatched ahead of routine ones, with correct order within each group

5. Suburb index (hash table and binary search tree)
Both structures store at least eight suburbs and support adding and finding a suburb. Names are case-insensitive.
The hash table uses a universal hash function (random scale and shift with a prime modulus) to spread keys evenly.
Alphabetical listing: the binary search tree produces a sorted list using an in-order traversal, with no extra sorting. A hash table stores keys in no particular order, so it would need to collect all the keys and sort them first.
Extension: the hash table also tracks the number of incidents per suburb, which suits it because each suburb is found directly by name.
Concepts used

Priority queues and heaps, hash tables and collision handling (chaining), dynamic resizing, binary search trees and in-order traversal, custom exceptions, test cases, and time-complexity comparison.

How to run
Open ITDPA2_ProjectCode.ipynb in Google Colab or Jupyter Notebook.
Run the cells from top to bottom. Each section prints its own output.
Some classes (such as IncidentQueue and VehicleTable) are redefined in later sections as they were improved, so run the cells in order.

Screenshots
<img width="1259" height="403" alt="Screenshot 2026-10-25 155638" src="https://github.com/user-attachments/assets/537042e4-c956-4c38-aa6e-01b0cb50322c" />
<img width="1287" height="388" alt="Screenshot 2026-10-25 222309" src="https://github.com/user-attachments/assets/1c1edc65-be42-4e07-bb43-566b26fdf59e" />
<img width="1244" height="413" alt="Screenshot 2026-10-26 114105" src="https://github.com/user-attachments/assets/0dec4f8b-56ed-40d4-8c77-3207029a074b" />
<img width="1265" height="437" alt="Screenshot 2026-10-26 162047" src="https://github.com/user-attachments/assets/f2dc112e-d926-4335-944b-bdb30799beac" />
<img width="1006" height="418" alt="Screenshot 2026-10-29 165007" src="https://github.com/user-attachments/assets/55d9f93c-5e12-4a9d-958e-4040c1e5f4d7" />
<img width="1078" height="425" alt="Screenshot 2026-10-29 170643" src="https://github.com/user-attachments/assets/ba7d3f30-b23e-47ae-97f6-7d595a753dfd" />
<img width="991" height="430" alt="Screenshot 2026-10-29 175629" src="https://github.com/user-attachments/assets/21a19c23-0661-4b07-9f7b-f43ee64856a5" />





