import time

def countdown(n):
    while n > 0:
        print(n)
        time.sleep(1)  # waits for 1 second
        n -= 1
    print("Time's up!")

# Example usage:
countdown(5)
///
5
4
3
2
1
Time's up!
///
