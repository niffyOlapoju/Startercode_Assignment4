from drivers.booking_driver import BookingDriver


def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.booked_ticket_count() == 2
    assert driver.remaining_seats() == 18


def test_minimum_age_and_exact_seat_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("Alex", 13)

    # When
    driver.book_tickets(5)

    # Then
    assert driver.booking_successful() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.booked_ticket_count() == 5
    assert driver.remaining_seats() == 0


def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful() is False
    assert driver.booking_message() == (
        "Customer does not meet age requirement"
    )
    assert driver.remaining_seats() == 20


def test_zero_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert driver.booking_successful() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_negative_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(-1)

    # Then
    assert driver.booking_successful() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_insufficient_available_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(6)

    # Then
    assert driver.booking_successful() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.remaining_seats() == 5


def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 0)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_successful() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.remaining_seats() == 0