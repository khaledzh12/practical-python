
def separator(title):
    print("\n" + "=" * 10 + f" {title} " + "=" * 10)


# ---------------------------------------------------------------
# 1) if / elif / else: checks the value of x and prints a message
#    depending on which condition it satisfies
# ---------------------------------------------------------------
def example_if_elif_else():
    x = -3  # instead of input(), try changing this to any number
    if x < 0:
        x = 0
        print('Negative changed to zero')
    elif x == 0:
        print('zero')
    elif x == 1:
        print('single')
    else:
        print('More')


# ---------------------------------------------------------------
# 2) for loop: iterates over a list of words and prints each word
#    together with its length
# ---------------------------------------------------------------
def example_for_words():
    words = ['Window', 'cat', 'car']
    for w in words:
        print(w, len(w))


# ---------------------------------------------------------------
# 3) deleting items from a dict while iterating (must use copy()
#    to avoid a "dictionary changed size during iteration" error)
# ---------------------------------------------------------------
def example_dict_delete_inactive():
    users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}
    for user, status in users.copy().items():
        if status == 'inactive':
            del users[user]
    print(users)


# ---------------------------------------------------------------
# 4) building a new dict containing only the active users (a safer
#    alternative to deleting while iterating)
# ---------------------------------------------------------------
def example_dict_build_active():
    users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}
    active_users = {}
    for user, status in users.items():
        if status == 'active':
            active_users[user] = status
    print(active_users)


# ---------------------------------------------------------------
# 5) range(1000): generates numbers on demand without storing them
#    all in memory. Reduced to range(5) here so it doesn't print
#    1000 lines — get the idea, then bump it back up if you like
# ---------------------------------------------------------------
def example_range_loop():
    for i in range(5):  # try changing this back to range(1000)
        print(i)


# ---------------------------------------------------------------
# 6) examples of list(range(...)) with different arguments
#    (start / stop / step)
# ---------------------------------------------------------------
def example_range_variants():
    print(list(range(5, 10)))
    print(list(range(0, 10, 3)))
    print(list(range(-10, -100, -30)))


# ---------------------------------------------------------------
# 7) using range(len(...)) to access both the index and the value
# ---------------------------------------------------------------
def example_range_len():
    a = ['Ahamed', 'khalid', 'Mohamed', 'Ali', 'Abdullah']
    for i in range(len(a)):
        print(i, a[i])


# ---------------------------------------------------------------
# 8) sum(range(4)) = 0+1+2+3 = 6
# ---------------------------------------------------------------
def example_sum_range():
    print(sum(range(4)))


# ---------------------------------------------------------------
# 9) finding prime numbers: if a divisor is found, break out of
#    the inner loop; if no divisor is found, the for...else clause
#    runs and prints that the number is prime
# ---------------------------------------------------------------
def example_prime_numbers():
    for n in range(2, 10):
        for x in range(2, n):
            if n % x == 0:
                print(f"{n} equals {x} * {n // x}")
                break
        else:
            print(n, 'is a prime number')


# ---------------------------------------------------------------
# 10) continue: skips the rest of the loop body when the number is
#     even, and moves straight on to the next number
# ---------------------------------------------------------------
def example_continue():
    for num in range(2, 10):
        if num % 2 == 0:
            print(f"Found an even number {num}")
            continue
        print(f"Found an odd number {num}")


# ---------------------------------------------------------------
# 11) a simple match statement: returns a text message based on an
#     HTTP status code
# ---------------------------------------------------------------
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case 420:
            return "Something's wrong with the internet"
        case 401 | 403:
            return "Not allowed"
        case _:
            return "Something else"


def example_match_http_error():
    for code in (404, 418, 401, 500):
        print(code, "->", http_error(code))


# ---------------------------------------------------------------
# 12) match on a tuple (a coordinate point): distinguishes the
#     origin, a point on the Y axis, a point on the X axis, or a
#     general point
# ---------------------------------------------------------------
def where_is_point(point):
    match point:
        case (0, 0):
            print("Origin")
        case (0, y):
            print(f"Y={y}")
        case (x, 0):
            print(f"X={x}")
        case (x, y):
            print(f"X={x}, Y={y}")
        case _:
            raise ValueError("Not a point")


def example_match_tuple_point():
    for p in [(0, 0), (0, 5), (7, 0), (3, 4)]:
        where_is_point(p)


# ---------------------------------------------------------------
# 13) match on class instances (Point): same idea as above, but
#     using object.x and object.y attributes
# ---------------------------------------------------------------
class Point:
    __match_args__ = ('x', 'y')  # allows positional matching like Point(x1, y1)

    def __init__(self, x, y):
        self.x = x
        self.y = y


def where_is_object(point):
    match point:
        case Point(x=0, y=0):
            print("Origin")
        case Point(x=0, y=y):
            print(f"Y={y}")
        case Point(x=x, y=0):
            print(f"X={x}")
        case Point():
            print("Somewhere else")
        case _:
            print("Not a point")


def example_match_class_point():
    where_is_object(Point(0, 0))
    where_is_object(Point(3, 5))


# ---------------------------------------------------------------
# 14) using __match_args__ so patterns can be written without
#     field names (x, y) instead of (x=x, y=y), matched against a
#     list of points
# ---------------------------------------------------------------
class PointWithArgs:
    __match_args__ = ('x', 'y')

    def __init__(self, x, y):
        self.x = x
        self.y = y


def example_match_args_list():
    points = [PointWithArgs(0, 0)]
    match points:
        case []:
            print("No points")
        case [PointWithArgs(0, 0)]:
            print("The origin")
        case [PointWithArgs(x, y)]:
            print(f"Single point {x}, {y}")
        case [PointWithArgs(0, y1), PointWithArgs(0, y2)]:
            print(f"Two on the Y axis at {y1}, {y2}")
        case _:
            print("Something else")


# ---------------------------------------------------------------
# 15) guard condition (if inside a case): the case only matches if
#     the condition after if is true; here it checks whether the
#     point lies on the diagonal line x = y
# ---------------------------------------------------------------
def example_match_guard():
    for point in [(3, 3), (3, 4)]:
        match point:
            case (x, y) if x == y:
                print(f"Y=X at {x}")
            case (x, y):
                print("Not on the diagonal")


# ---------------------------------------------------------------
# 16) match with "as": captures the whole object under the name p2
#     while also unpacking its inner values x2, y2
# ---------------------------------------------------------------
def example_match_as():
    points = (Point(1, 2), Point(3, 4))
    match points:
        case (Point(x1, y1), Point(x2, y2) as p2):
            print("First point:", x1, y1)
            print("Second point:", x2, y2)
            print("Full second object:", p2)
        case _:
            print("No match")


# ---------------------------------------------------------------
# 17) match with an Enum: checks a color value and prints a
#     different sentence for each color
# ---------------------------------------------------------------
from enum import Enum


class Color(Enum):
    RED = 'red'
    GREEN = 'green'
    BLUE = 'blue'


def example_match_enum():
    color = Color('blue')  # instead of input(), try Color('red') or Color('green')
    match color:
        case Color.RED:
            print("I see red!")
        case Color.GREEN:
            print("Grass is green")
        case Color.BLUE:
            print("I'm feeling the blues :(")


# ---------------------------------------------------------------
# 18) fib: prints a Fibonacci series directly (values less than n)
# ---------------------------------------------------------------
def fib(n):
    """Print a Fibonacci series less than n."""
    a, b = 0, 1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
    print()


def example_fib():
    f = fib  # the function itself can be stored in a variable and called from it
    f(2000)


# ---------------------------------------------------------------
# 19) fib2: same idea, but returns the values as a list instead of
#     printing them directly
# ---------------------------------------------------------------
def fib2(n):
    """Return a list containing the Fibonacci series up to n."""
    result = []
    a, b = 0, 1
    while a < n:
        result.append(a)
        a, b = b, a + b
    return result


def example_fib2():
    f100 = fib2(100)
    print(f100)


# ---------------------------------------------------------------
# 20) ask_ok: an interactive function with default arguments
#     (retries, reminder) that asks the user for a y/n answer and
#     retries a limited number of times before raising an error.
#     Left uncalled here since it genuinely waits on input(); try
#     it yourself interactively if you'd like.
# ---------------------------------------------------------------
def ask_ok(prompt, retries=4, reminder='Please try again!'):
    while True:
        reply = input(prompt)
        if reply in {'y', 'ye', 'yes'}:
            return True
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        retries = retries - 1
        if retries < 0:
            raise ValueError('invalid user response')
        print(reminder)


def example_ask_ok_note():
    print("ask_ok(prompt) is ready — try it yourself by running:")
    print(">>> ask_ok('Do you really want to quit?')")


# ---------------------------------------------------------------
# 21) the default-argument trap: the default value is evaluated
#     only once, at the time the function is defined, so changing
#     i afterward doesn't affect the default
# ---------------------------------------------------------------
def example_default_arg_evaluated_once():
    i = 5

    def f(arg=i):
        print(arg)

    i = 6
    f()  # prints 5, not 6, because the default was computed when f was defined


# ---------------------------------------------------------------
# 22) the danger of mutable default arguments: the list L is
#     shared across all calls and keeps accumulating instead of
#     starting fresh each time
# ---------------------------------------------------------------
def f_mutable_default(a, L=[]):
    L.append(a)
    return L


def example_mutable_default_bug():
    print(f_mutable_default(1))
    print(f_mutable_default(2))
    print(f_mutable_default(3))  # [1, 2, 3] instead of just [3]


# ---------------------------------------------------------------
# 23) the correct fix: use None as the default and create a fresh
#     list inside the function on every call
# ---------------------------------------------------------------
def f_fixed_default(a, L=None):
    if L is None:
        L = []
    L.append(a)
    return L


def example_fixed_default():
    print(f_fixed_default(1))
    print(f_fixed_default(2))
    print(f_fixed_default(3))  # [1], [2], [3] — each one on its own
