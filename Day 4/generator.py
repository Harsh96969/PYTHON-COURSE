# A generator is a function that uses `yield` to produce values one at a time.
# It pauses at each `yield` and resumes where it stopped when iterated again.
# It is memory-efficient because it produces values lazily instead of storing all of them.


def count_up_to(limit):
    for number in range(1, limit + 1):
        yield number


print(list(count_up_to(3)))  # Example output: [1, 2, 3]
