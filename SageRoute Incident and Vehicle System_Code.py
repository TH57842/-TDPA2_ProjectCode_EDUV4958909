# -*- coding: utf-8 -*-

#2.1 

#1.Stores incoming incidents with an appropriate priority.

#priority value for life threateing incidents
CRITICAL = 1
#priority value for routine incidents
ROUTINE = 2

#maps the priority number
LABELS = {CRITICAL: "CRITICAL",
          ROUTINE: "ROUTINE"}

#min heap
class IncidentQueue:
    def __init__(self):
        self._data = []
        self._counter = 0

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]

    def _upheap(self, j):
        parent = (j - 1) // 2
        # 2. Allows routine incidents to be processed in the order received.
        if j > 0 and self._data[j][:2] < self._data[parent][:2]:
            self._swap(j, parent)
            self._upheap(parent)

    def _downheap(self, j):
        n = len(self._data)
        small = j
        for child in (2 * j + 1, 2 * j + 2):
          #remember more urgent child
            if child < n and self._data[child][:2] < self._data[small][:2]:
                small = child
        if small != j:
            self._swap(j, small)
            self._downheap(small)

    def log_incident(self, description, priority):
        self._counter += 1
        self._data.append((priority, self._counter, description))
        self._upheap(len(self._data) - 1)
        return self._counter

    # 3. Allows critical incidents to be dispatched ahead of routine incidents
    def dispatch_next(self):
        self._swap(0, len(self._data) - 1)
        incident = self._data.pop()
        self._downheap(0)
        return incident

if __name__ == "__main__":
  queue = IncidentQueue()

    # 4. Demonstrates the result using at least four incidents, including both routine and critical incidents
  arrivals = [
        ("Noise complaint in south Ridgeview", ROUTINE),
        ("Cardiac arrest at belgravia street", CRITICAL),
        ("Minor fender-bender on Main Road", ROUTINE),
        ("Structure fire with trapped people", CRITICAL),
        ("physical altercation north ridgeview", CRITICAL),]

  for description, priority in arrivals:
        seq = queue.log_incident(description, priority)

  print("Incidents dispatched")
  order = 1
  dispatched_sequence = []
  while not queue.is_empty():
        priority, seq, description = queue.dispatch_next()
        dispatched_sequence.append(seq)
        print(f"Dispatch {order}: [{LABELS[priority]:8}] (arrived #{seq}) {description}")
        order += 1

#vehicles detail
class VehicleRecord:
    def __init__(self, unit_type, status, crew, location):
        self.unit_type = unit_type
        self.status = status
        self.crew = crew
        self.location = location

#hash table
class VehicleTable:
    def __init__(self, cap=11):
        self._table = cap * [None]
        self._n = 0
    #number of vehicles stored
    def __len__(self):
        return self._n

    def _hash(self, key):
        return hash(key) % len(self._table)

    #stores the vehicle record under its fleet number
    def add(self, key, record):
        j = self._hash(key)
        if self._table[j] is None:
            self._table[j] = []
        for pair in self._table[j]:
            if pair[0] == key:
                pair[1] = record
                return
        self._table[j].append([key, record])
        self._n += 1
        if self._n > len(self._table) // 2:
            self._resize(2 * len(self._table) - 1)

    #returns record based off fleet number
    def get(self, key):
        bucket = self._table[self._hash(key)]
        if bucket is not None:
            for pair in bucket:
                if pair[0] == key:
                    return pair[1]

    #grows array when more vehicles added
    def _resize(self, new_cap):
        old = [pair for bucket in self._table if bucket is not None for pair in bucket]
        self._table = new_cap * [None]
        self._n = 0
        for key, record in old:
            self.add(key, record)


#demonstration
fleet = VehicleTable()

fleet.add("FIRE-105", VehicleRecord("Fire truck", "Available", ["P. Hoskins", "T. Solomen"], "Ridgeview South"))
fleet.add("TRF-467", VehicleRecord("Traffic car", "En route", ["S. Lawrence", "L. Smith"], "north Ridgeview"))
fleet.add("AMB-300", VehicleRecord("Ambulance", "On-scene", ["M. Mia", "D. Jacobs"], "Belgravia Street"))
fleet.add("AMB-106", VehicleRecord("Ambulance", "Avaialble", ["G. Parker", "R. Botha"], "East Avenue"))

#retrive a vehicle
lookup_key = "AMB-300"
v = fleet.get(lookup_key)
print(f"\nLookup: {lookup_key}")
print(f"  Type:     {v.unit_type}")
print(f"  Status:   {v.status}")
print(f"  Crew:     {', '.join(v.crew)}")
print(f"  Location: {v.location}")


#2.3 

CRITICAL = 1
ROUTINE = 2
LABELS = {CRITICAL: "CRITICAL",
          ROUTINE: "ROUTINE"}

# 1)Handling: An attempt to dispatch when no incidents are waiting
class Empty(Exception):
    pass

class IncidentQueue:
    def __init__(self):
        self._data = []
        self._counter = 0

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]

    def _upheap(self, j):
        parent = (j - 1) // 2
        if j > 0 and self._data[j][:2] < self._data[parent][:2]:
            self._swap(j, parent)
            self._upheap(parent)

    def _downheap(self, j):
        n = len(self._data)
        small = j
        for child in (2 * j + 1, 2 * j + 2):
            if child < n and self._data[child][:2] < self._data[small][:2]:
                small = child
        if small != j:
            self._swap(j, small)
            self._downheap(small)

    def log_incident(self, description, priority):
      # 2)Handling: An attempt to add an incident with a missing or invalid priority/severity.
      if priority is None:
            raise ValueError("Priority is missing")
      if isinstance(priority, bool) or priority not in (CRITICAL, ROUTINE):
            raise ValueError(f"Invalid priority {priority!r}: must be {CRITICAL} (CRITICAL) OR {ROUTINE} (ROUTINE).")
      self._counter += 1
      self._data.append((priority, self._counter, description))
      self._upheap(len(self._data) - 1)
      return self._counter

    def dispatch_next(self):
      #empty queue error handling
      if self.is_empty():
          raise Empty("No incidents are waiting to be dispatched.")
      self._swap(0, len(self._data) - 1)
      incident = self._data.pop()
      self._downheap(0)
      return incident

class VehicleRecord:
    def __init__(self, unit_type, status, crew, location):
        self.unit_type = unit_type
        self.status = status
        self.crew = crew
        self.location = location

class VehicleTable:
    def __init__(self, cap=11):
        self._table = cap * [None]
        self._n = 0

    def __len__(self):
        return self._n

    def _hash(self, key):
        return hash(key) % len(self._table)

    def add(self, key, record):
        j = self._hash(key)
        if self._table[j] is None:
            self._table[j] = []
        for pair in self._table[j]:
            if pair[0] == key:
                pair[1] = record
                return
        self._table[j].append([key, record])
        self._n += 1
        if self._n > len(self._table) // 2:
            self._resize(2 * len(self._table) - 1)

    def get(self, key):
        bucket = self._table[self._hash(key)]
        if bucket is not None:
            for pair in bucket:
                if pair[0] == key:
                    return pair[1]
        # 3)Handling: A lookup for a vehicle registration/fleet number that does not exist.
        raise KeyError(f"No vehicle found with fleet number {key!r}.")

    def _resize(self, new_cap):
        old = [pair for bucket in self._table if bucket is not None for pair in bucket]
        self._table = new_cap * [None]
        self._n = 0
        for key, record in old:
            self.add(key, record)


#Demonstration
queue = IncidentQueue()
fleet = VehicleTable()

fleet = VehicleTable()
fleet.add("FIRE-105", VehicleRecord("Fire truck", "Available", ["P. Hoskins", "T. Solomen"], "Ridgeview South"))
fleet.add("TRF-467", VehicleRecord("Traffic car", "En route", ["S. Lawrence", "L. Smith"], "north Ridgeview"))
fleet.add("AMB-300", VehicleRecord("Ambulance", "On-scene", ["M. Mia", "D. Jacobs"], "Belgravia Street"))
fleet.add("AMB-106", VehicleRecord("Ambulance", "Avaialble", ["G. Parker", "R. Botha"], "East Avenue"))

# attempt to dispatch with no incidents
try:
    queue.dispatch_next()
except Empty as e:
    print("Empty queue:", e)

# missing vehicle
try:
    fleet.get("TRF-110")
except KeyError as e:
    print("Missing vehicle:", e.args[0])

#missing invalid priority
arrivals = [
        ("Noise complaint in south Ridgeview", ROUTINE),
        ("Cardiac arrest at belgravia street", CRITICAL),
        ("Minor fender-bender on Main Road", ROUTINE),
        ("Structure fire with trapped people", CRITICAL),
        ("physical altercation north ridgeview", CRITICAL),]
for description, priority in arrivals:
        seq = queue.log_incident(description, priority)

for priority in (None, 5):
    try:
        queue.log_incident("Fire reported", priority)
    except ValueError as e:
        print("Invalid priority:", e)

#2.4 

CRITICAL = 1
ROUTINE = 2
LABELS = {CRITICAL: "CRITICAL",
          ROUTINE: "ROUTINE"}

class Empty(Exception):
    pass

class IncidentQueue:
    def __init__(self):
        self._data = []
        self._counter = 0

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]

    def _upheap(self, j):
        parent = (j - 1) // 2
        if j > 0 and self._data[j][:2] < self._data[parent][:2]:
            self._swap(j, parent)
            self._upheap(parent)

    def _downheap(self, j):
        n = len(self._data)
        small = j
        for child in (2 * j + 1, 2 * j + 2):
            if child < n and self._data[child][:2] < self._data[small][:2]:
                small = child
        if small != j:
            self._swap(j, small)
            self._downheap(small)

    def log_incident(self, description, priority):
      if priority is None:
            raise ValueError("Priority is missing")
      if isinstance(priority, bool) or priority not in (CRITICAL, ROUTINE):
            raise ValueError(f"Invalid priority {priority!r}: must be {CRITICAL} (CRITICAL) OR {ROUTINE} (ROUTINE).")
      self._counter += 1
      self._data.append((priority, self._counter, description))
      self._upheap(len(self._data) - 1)
      return self._counter

    def dispatch_next(self):
      if self.is_empty():
          raise Empty("No incidents are waiting to be dispatched.")
      self._swap(0, len(self._data) - 1)
      incident = self._data.pop()
      self._downheap(0)
      return incident

class VehicleRecord:
    def __init__(self, unit_type, status, crew, location):
        self.unit_type = unit_type
        self.status = status
        self.crew = crew
        self.location = location

class VehicleTable:
    def __init__(self, cap=11):
        self._table = cap * [None]
        self._n = 0

    def __len__(self):
        return self._n

    def _hash(self, key):
        return hash(key) % len(self._table)

    def add(self, key, record):
        j = self._hash(key)
        if self._table[j] is None:
            self._table[j] = []
        for pair in self._table[j]:
            if pair[0] == key:
                pair[1] = record
                return
        self._table[j].append([key, record])
        self._n += 1
        if self._n > len(self._table) // 2:
            self._resize(2 * len(self._table) - 1)

    def get(self, key):
        bucket = self._table[self._hash(key)]
        if bucket is not None:
            for pair in bucket:
                if pair[0] == key:
                    return pair[1]
        raise KeyError(f"No vehicle found with fleet number {key!r}.")

    def _resize(self, new_cap):
        old = [pair for bucket in self._table if bucket is not None for pair in bucket]
        self._table = new_cap * [None]
        self._n = 0
        for key, record in old:
            self.add(key, record)

#Test Case
def check(number, tested, expected, actual):
    result = "PASS" if actual == expected else "FAIL"
    print(f"Test {number}: {tested}\n  Expected: {expected}\n  Actual:   {actual}\n  Result:   {result}\n")

def error_raised(action):
    try:
        action()
        return "No error"
    except Exception as e:
        return type(e).__name__

def dispatch_order(queue):
    order = []
    while not queue.is_empty():
        order.append(queue.dispatch_next()[1])
    return order

#Test case 1: a vehicle is retrieved by its fleet number
fleet = VehicleTable()
fleet.add("FIRE-105", VehicleRecord("Fire truck", "Available", ["P. Hoskins", "T. Solomen"], "Ridgeview South"))
fleet.add("TRF-467", VehicleRecord("Traffic car", "En route", ["S. Lawrence", "L. Smith"], "north Ridgeview"))
fleet.add("AMB-300", VehicleRecord("Ambulance", "On-scene", ["M. Mia", "D. Jacobs"], "Belgravia Street"))
fleet.add("AMB-106", VehicleRecord("Ambulance", "Avaialble", ["G. Parker", "R. Botha"], "East Avenue"))
check(1, "Lookup of TRF-467 returns the correct vehicle record", ("Traffic car", "En route"),
      (fleet.get("TRF-467").unit_type, fleet.get("TRF-467").status))

#Test case 2: dispatching from an empty queue
check(2, "dispatching from an empty queue which should return error", "empty",error_raised(IncidentQueue().dispatch_next))

#Test case 3:missing or invalid priority
queue = IncidentQueue()
queue.log_incident("Cardiac arrest in belgravia street", CRITICAL)
check(3, "Missing and invalid priority rejected, queue size must stay the same", ("ValueError", "ValueError", 1),
      (error_raised(lambda: queue.log_incident("missing priority", None)), error_raised(lambda: queue.log_incident("invalid priority", 3)), len(queue)))

#Test case 4:lookup of fleet number that does not exist
check(4, "Lookup of a fleet number that does not exist", "KeyError", error_raised(lambda: fleet.get("POL-999")))

#Test case 5: critical incident is dispatched first
queue = IncidentQueue()
arrivals = [
        ("Noise complaint in south Ridgeview", ROUTINE),
        ("Cardiac arrest at belgravia street", CRITICAL),
        ("Minor fender-bender on Main Road", ROUTINE),
        ("Structure fire with trapped people", CRITICAL),
        ("physical altercation north ridgeview", CRITICAL),]
for description, priority in arrivals:
        seq = queue.log_incident(description, priority)
check(5, "Critical incidents dispatched ahead of routine ones, FIFO implemented correctly",
      [2, 4, 5, 1, 3], dispatch_order(queue))


#2.5 

#previous vehicle structure timing

import time

def average_time(lookup, key, repeats):
    start = time.perf_counter()
    for _ in range(repeats):
        lookup(key)
    return (time.perf_counter() - start) / repeats * 1_000_000

for n in (1_000, 100_000):
    table = VehicleTable()
    for i in range(n):
        table.add(f"V-{i}", VehicleRecord("Ambulance", "Available", [], "East Avenue"))
    key = f"V-{n - 1}"
    t = average_time(table.get, key, 1000)
    print(f"Hash table, {n:,} vehicles: {t:.3f} microseconds per lookup")

#2.5 

#Linear search timing
def linear_search(vehicles, key):
    for fleet_number, record in vehicles:
        if fleet_number == key:
            return record

for n in (1_000, 100_000):
    vehicle_list = []
    for i in range(n):
        vehicle_list.append((f"V-{i}", VehicleRecord("Ambulance", "Available", [], "Depot")))
    key = f"V-{n - 1}"
    t = average_time(lambda k: linear_search(vehicle_list, k), key, 100)
    print(f"Linear search, {n:,} vehicles: {t:.3f} microseconds per lookup")

#4.1 

from random import randrange

class HashTable:
  def __init__ (self,cap=11,p=109345121):
      self._table=cap * [None]
      self._n=0
      self._prime=p
      self._scale=1+randrange(p - 1)
      self._shift=randrange(p)

  def _hash_function(self,name):
    h = hash(name.lower())
    return(h * self._scale + self._shift) %self._prime %len(self._table)

#operation for adding suburb
  def add (self,name, incidents=None):
    j=self._hash_function(name)
    if self ._table[j] is None:
        self ._table[j] =[]
    for entry in self ._table[j]:
        if entry[0].lower() == name.lower():
            return False
    self._table[j].append([name, incidents if incidents is not None else []])
    self._n += 1
    if self._n > len(self._table) //2:
          self._resize(2 * len(self._table)-1)
    return True

#Hash table
#opertiong finding a specifc suburb
  def find(self, name):
      bucket = self._table[self._hash_function(name)]
      if bucket is not None:
        for entry in bucket:
          if entry[0].lower() == name.lower():
              return entry[1]
        return None

  def _resize(self,c):
    old =  [entry for bucket in self._table if bucket is not None
               for entry in bucket]
    self._table = c * [None]
    self._n = 0
    for name,incidents in old:
        self.add(name, incidents)

  def keys(self):
      return [entry[0] for bucket in self._table if bucket is not None for entry in bucket]

  def __len__(self):
      return self._n


#Binary search tree
class _Node:
  def __init__(self, name, incidents):
    self.name = name
    self.incidents = incidents
    self.left = None
    self.right = None

class BST:
  def __init__(self):
    self._root = None
    self._size = 0

#operation for adding a suburb
  def add(self, name, incidents=None):
    new = _Node(name, incidents if incidents is not None else [])
    if self._root is None:
        self._root = new
        self._size += 1
        return True
    current = self._root
    while True:
      if name.lower() == current.name.lower():
        return False
      if name.lower() < current.name.lower():
          if current.left is None:
              current.left = new
              break
          current = current.left
      else:
          if current.right is None:
              current.right = new
              break
          current = current.right
    self._size += 1
    return True

#operation for finding a specific suburb
  def find(self, name):
    current = self._root
    while current is not None:
      if name.lower() == current.name.lower():
        return current.incidents
      current = (current.left if name.lower() < current.name.lower()
                else current.right)
    return None

  def keys(self):
      result, stack, current = [], [], self._root
      while stack or current is not None:
        while current is not None:
          stack.append(current)
          current = current.left
        current = stack.pop()
        result.append(current.name)
        current = current.right
      return result

  def __len__(self):
      return self._size


#demonstration
suburbs = ["Ridgeview South", "Hillcrest", "Kennilworth", "Athlone", "FishHoek", "Ronderbosch", "Ridgeview North", "Lakeside"]

for label, index in [("Hash table", HashTable()), ("Binary search tree", BST())]:
    print(f"{label}")
    for name in suburbs:
        index.add(name)
    print(f"Suburbs stored: {len(index)}")
    for query in ["Kennilworth", "Hillcrest", "Claremont"]:
      found = index.find(query) is not None
      print(f"find {query!r}: {'FOUND' if found else 'NOT FOUND'}")
      print()


#4.2 

suburbs = ["Ridgeview South", "Hillcrest", "Kennilworth", "Athlone", "FishHoek", "Ronderbosch", "Ridgeview North", "Lakeside"]

bst = BST()
for name in suburbs:
    bst.add(name)

print("Alphabetical list:")
for number, suburb in enumerate(bst.keys(), start=1):
    print(f"{number}. {suburb}")


#4.3 

from random import randrange

class HashTable:
  def __init__ (self,cap=11,p=109345121):
      self._table=cap * [None]
      self._n=0
      self._prime=p
      self._scale=1+randrange(p - 1)
      self._shift=randrange(p)

  def _hash_function(self,name):
    h = hash(name.lower())
    return(h * self._scale + self._shift) %self._prime %len(self._table)

  def add (self,name, incidents=None):
    j=self._hash_function(name)
    if self ._table[j] is None:
        self ._table[j] =[]
    for entry in self ._table[j]:
        if entry[0].lower() == name.lower():
            return False
    self._table[j].append([name, incidents if incidents is not None else []])
    self._n += 1
    if self._n > len(self._table) //2:
          self._resize(2 * len(self._table)-1)
    return True

  def find(self, name):
      bucket = self._table[self._hash_function(name)]
      if bucket is not None:
        for entry in bucket:
          if entry[0].lower() == name.lower():
              return entry[1]
        return None

  def _resize(self,c):
    old =  [entry for bucket in self._table if bucket is not None
               for entry in bucket]
    self._table = c * [None]
    self._n = 0
    for name,incidents in old:
        self.add(name, incidents)

  def keys(self):
      return [entry[0] for bucket in self._table if bucket is not None for entry in bucket]

  def __len__(self):
      return self._n

  #4.3 extension: Maintain the number of incidents recorded for each suburb
  def record_incident(self, name, incident_id):
      incidents = self.find(name)
      if incidents is None:
          return False
      incidents.append(incident_id)
      return True

  def incident_count(self, name):
      incidents = self.find(name)
      if incidents is None:
          return None
      return len(incidents)


#demonstration
suburbs = ["Ridgeview South", "Hillcrest", "Kennilworth", "Athlone", "FishHoek", "Ronderbosch", "Ridgeview North", "Lakeside"]

index = HashTable()
for name in suburbs:
    index.add(name)
print("Incident counts before:", [index.incident_count(s) for s in suburbs])

index.record_incident("Hillcrest", "FIRE-443")
index.record_incident("Kennilworth", "TRF-002")
index.record_incident("Hillcrest", "AMB-113")
index.record_incident("Athlone", "AMB-354")
index.record_incident("Lakeside", "TRF-875")
index.record_incident("Athlone", "FRE-106")

for s in suburbs:
    print(f"{s}: {index.incident_count(s)} incident(s)")

