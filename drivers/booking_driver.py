from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Application Driver for automated acceptance testing."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # Given
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    # Given
    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    # When
    def book_tickets(self, count):
        self.result = self.system.book_ticket(
            self.customer,
            self.movie,
            count
        )
        return self.result

    # Then
    def booking_successful(self):
        return self.result["success"]

    def booking_message(self):
        return self.result["message"]

    def remaining_seats(self):
        return self.movie.available_seats

    def booked_ticket_count(self):
        return self.result.get("tickets", 0)