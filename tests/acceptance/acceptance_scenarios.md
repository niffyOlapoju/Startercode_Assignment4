# Feature: Movie Ticket Booking

The Movie Ticket Booking System allows eligible customers to book tickets while enforcing ticket quantity and seat availability requirements.

## Scenario 1: Successful booking

Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books 2 tickets  
Then the booking is successful  
And 18 seats remain available.

## Scenario 2: Minimum eligible age and exact seat availability

Given a movie has 5 available seats  
And a customer is 13 years old  
When the customer books 5 tickets  
Then the booking is successful  
And 0 seats remain available.

## Scenario 3: Underage customer

Given a movie has 20 available seats  
And a customer is 12 years old  
When the customer books 2 tickets  
Then the booking is unsuccessful  
And the customer does not meet the age requirement  
And 20 seats remain available.

## Scenario 4: Zero ticket quantity

Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books 0 tickets  
Then the booking is unsuccessful  
And the ticket quantity is invalid  
And 20 seats remain available.

## Scenario 5: Negative ticket quantity

Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books -1 tickets  
Then the booking is unsuccessful  
And the ticket quantity is invalid  
And 20 seats remain available.

## Scenario 6: Insufficient available seats

Given a movie has 5 available seats  
And a customer is 25 years old  
When the customer books 6 tickets  
Then the booking is unsuccessful  
And there are not enough seats available  
And 5 seats remain available.

## Scenario 7: Sold-out movie

Given a movie has 0 available seats  
And a customer is 25 years old  
When the customer books 1 ticket  
Then the booking is unsuccessful  
And the movie is sold out  
And 0 seats remain available.