import sys
print(sys.argv)
# Imports the sys module and prints the full list of command-line arguments,
# where sys.argv[0] is always the script name itself.

sys.argv == ["script.py", "hello", "world"]
# Example: running `python script.py hello world`
# sys.argv[0] = "script.py" (script name)
# sys.argv[1] = "hello" (first extra argument)
# sys.argv[2] = "world" (second extra argument)

sys.argv == ["-c", "arg1", "arg2"]
# Example: running `python -c "some command" arg1 arg2`
# sys.argv[0] is set to "-c" because the -c flag was used
# any options/args after the command are left in sys.argv for it to use

sys.argv == ["http.server", "8000"]
# Example: running `python -m http.server 8000`
# sys.argv[0] is set to the full module name ("http.server") when -m is used
# sys.argv[1] = "8000" (port number passed as an argument to the module)

sys.argv == ["-"]
# Example: running `python -` (reading script from standard input/stdin)
# sys.argv[0] is set to "-" and no other arguments were passed

sys.argv == ["test.py", "arg1", "arg2"]
# Example: running `python test.py arg1 arg2`
# sys.argv[0] = "test.py", followed by two extra arguments

import sys

for arg in sys.argv[1:]:
    print("Argument:", arg)
# Loops over sys.argv starting from index 1 (skipping the script name)
# and prints each actual argument passed on the command line