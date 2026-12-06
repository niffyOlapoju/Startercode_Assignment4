from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    print("================================")
    print("   Movie Ticket Booking System")
    print("================================")

    movie = Movie("The Batman", 20)
    customer = Customer("John", 25)
    system = BookingSystem()

    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name}")
    print(f"Customer age: {customer.age}")
    print(f"Available seats: {movie.available_seats}")
    print("Requested tickets: 2")

    result = system.book_ticket(customer, movie, 2)

    print(f"Booking result: {result['message']}")
    print(f"Remaining seats: {movie.available_seats}")

    if result["success"]:
        print("Application executed successfully.")
    else:
        print("Booking failed.")


if __name__ == "__main__":
    main()