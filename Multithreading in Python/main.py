# Multithreading in Python
# This program demonstrates running multiple tasks (chores) at the same time using threads.
# Instead of waiting for one task to finish before starting the next (sequential),
# threads allow tasks to run concurrently, reducing total execution time.

import threading as thread   # Import the threading module (alias as thread)
import time                  # Import time module for sleep (simulating work)


# Function to simulate walking a dog
def walk_dog(first, last):
    time.sleep(8)   # Simulate a task that takes 8 seconds
    print(f"You finish walking the {first} {last}")

# Function to simulate taking out the trash
def take_out_trash():
    time.sleep(2)   # Simulate a task that takes 2 seconds
    print("You take out the trash")
    
# Function to simulate getting the mail
def get_mail():
    time.sleep(4)   # Simulate a task that takes 4 seconds
    print("You get the mail")


# --- Sequential execution (runs one by one, blocking each other) ---
# walk_dog("Scooby", "Doo")
# take_out_trash()
# get_mail()


# --- Multithreading execution (tasks run in parallel) ---

# Create thread for walking the dog (with arguments)
chore1 = thread.Thread(target=walk_dog, args=("Scooby", "Doo"))
chore1.start()   # Start the thread

# Create thread for taking out the trash
chore2 = thread.Thread(target=take_out_trash)
chore2.start()

# Create thread for getting the mail
chore3 = thread.Thread(target=get_mail)
chore3.start()

# Wait for all threads to finish before moving on
chore1.join()
chore2.join()
chore3.join()

# Print this only after all chores are done
print("All chores are complete!")
