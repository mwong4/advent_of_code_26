# advent_of_code_26

Advent of code for 2026!

## Setup

To participate, add your name to the `PARTICIPANT_NAMES` array in `populate.py` before running the script.

```CLI
$ py populate.py
WARNING, THIS WILL CLEAR ALL PREVIOUSLY WRITTEN CODE. DO YOU WANT TO CONTINUE?
Type 'y' to confirm: y
```

**WARNING** This will clear all previous work, only run this at the start

## To Test

There is no way to test the accuracy of the script except to run it directly and
check the output on Advent of Code. All code is assumed to be accurate.

To test the speed of a script, use the following command.

```CLI
$ py timer.py <day> [<name>]
```

Where `<day>` is an integer between 1 and 12 and the optional parameter `<name>` is a substring
of the name of the person you want to test. Note that this is case sensitive.

#### Examples:

The following tests all participants code for day 4.

```CLI
$ py timer.py 4
```

The following tests Bob's code for day 2.

```CLI
$ py timer.py 2 Bob
```

The following will test Bob's code for day 2 but will also test Cornelia's code for day 2.

```CLI
$py timer.py 2 o
```
