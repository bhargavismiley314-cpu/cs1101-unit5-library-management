# Question 1: Managing a list of library book titles
# a. Create a list of book titles
book_titles = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial book list:", book_titles)

# b. Add two more books to the list using append()
book_titles.append("To Kill a Mockingbird")
book_titles.append("The Great Gatsby")
print("After appending two books:", book_titles)

# c. Remove one book that has been damaged using remove()
book_titles.remove("Moby Dick")
print("After removing damaged book:", book_titles)

# d. Sort the list alphabetically and display the final list using sort()
book_titles.sort()
print("Final alphabetically sorted book list:", book_titles)