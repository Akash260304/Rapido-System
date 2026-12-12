# Rapido Ride Booking System

A Python-based ride-booking application developed to demonstrate Object-Oriented Programming (OOP) concepts through a real-world ride-hailing system.

## Overview

The Rapido Ride Booking System simulates the basic functionality of a ride-hailing platform. It allows customers to request rides, captains to accept or reject requests, and the system to calculate fares and process payments.

The project focuses on implementing OOP principles, modular programming, exception handling, and testing.

## Features

- **User Management:** Manage customer and captain details.
- **Vehicle Management:** Support for Bike, Auto, and Car.
- **Captain Management:** Assign vehicles and manage captain availability.
- **Helmet Validation:** Ensure captains have helmets when assigned a bike.
- **Ride Management:** Request, assign, start, complete, cancel, and reject rides.
- **Fare Calculation:** Calculate fares based on vehicle type, base fare, and distance.
- **Payment Management:** Process payments and refunds through the customer wallet.
- **Exception Handling:** Handle invalid operations and insufficient wallet balance.

## OOP Concepts Implemented

- **Inheritance:** Customer and Captain inherit from the User class. Bike, Auto, and Car inherit from Vehicle.
- **Encapsulation:** Manage internal attributes using private variables and properties.
- **Polymorphism:** Implement method overriding in different vehicle classes.
- **Composition:** Captain has a Vehicle, and Ride interacts with Customer, Captain, and Payment objects.
- **Abstraction:** Separate responsibilities into different classes and modules.

## Project Structure

```text
Rapido_System/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── customer.py
│   └── captain.py
│
├── vehicles/
│   ├── __init__.py
│   ├── vehicle.py
│   ├── bike.py
│   ├── auto.py
│   └── car.py
│
├── rides/
│   ├── __init__.py
│   ├── ride.py
│   └── ride_price.py
│
├── payments/
│   ├── __init__.py
│   └── payment.py
│
└── tests/
    ├── __init__.py
    ├── test_ride.py
    ├── test_payment.py
    └── test_vehicle.py
```

## Technologies Used

- Python 3.12+
- Object-Oriented Programming
- Exception Handling
- Pytest (for testing)

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/Akash260304/Rapido-System.git
```

**2. Navigate to the project directory**

```bash
cd Rapido_System
```

**3. Run the application**

```bash
python main.py
```

## Running Tests

Install pytest:

```bash
pip install pytest
```

Run all tests:

```bash
python -m pytest
```

## Ride Lifecycle

```text
REQUESTED
    |
    v
ASSIGNED
    |
    v
ONGOING
    |
    v
COMPLETED
```

Additional ride outcomes include:

- CANCELLED
- REJECTED (can return to REQUESTED when another captain is needed)

## Future Enhancements

- Database integration for persistent data storage.
- Automated ride assignment.
- Ride ratings and reviews.
- Payment gateway integration.
- Logging and improved error handling.
- REST API development.

## Author

Developed as a Python OOP learning project to strengthen practical understanding of object-oriented design and software development.