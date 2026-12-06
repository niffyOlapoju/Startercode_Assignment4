# Movie Ticket Booking System

CSCN73010 – Software Quality III: Build and Release

Assignment 4 – Fall 2026

Author: Nifemi Olapoju

## Project Overview

The Movie Ticket Booking System is a Python application that allows customers to book movie tickets while enforcing business rules related to customer age, ticket quantity and seat availability.

## Business Rules

1. Customers must be at least 13 years old.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Requirements

- Python 3.10 or higher
- pip
- setuptools
- wheel
- build
- pytest

## Installation

```bash
python -m pip install -e .
```

## Running the Application

```bash
python -m movie_booking
```

Alternatively:

```bash
movie-booking
```

## Building the Package

```bash
python -m pip install build
python -m build
```

The source distribution and wheel distribution are generated in the `dist` directory.

## Running Automated Tests

```bash
python -m pip install pytest
python -m pytest -v
```

## Application Driver Layer

The Application Driver Layer provides an abstraction between the acceptance tests and the application's implementation. It allows acceptance tests to express business requirements using Given/When/Then scenarios without directly interacting with the underlying application classes.

## Repository

https://github.com/niffyOlapoju/Startercode_Assignment4