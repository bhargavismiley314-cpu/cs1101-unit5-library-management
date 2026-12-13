# Question 4: Indexing and slicing weekly borrowing statistics
borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# a. Extract records from week 2 to week 5 using slicing
weeks_2_to_5 = borrowed_books[1:5]

# b. Replace the number of books borrowed in week 1 with 20 using indexing
borrowed_books[0] = 20

# c. Display the updated list and the sliced portion
print("Updated weekly borrowing list:", borrowed_books)
print("Books borrowed from week 2 to week 5:", weeks_2_to_5)