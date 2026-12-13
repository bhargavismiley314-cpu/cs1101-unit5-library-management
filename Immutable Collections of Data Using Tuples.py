# Question 2: Storing immutable borrower details using a tuple
# a. Create a tuple representing a borrower's name, library ID, and membership date
borrower_details = ("John Doe", "B1023", "2025-10-15")

# b. Attempt to modify one element in the tuple and observe the result
try:
    borrower_details[1] = "B9999"
except TypeError as error:
    print("Observation when modifying tuple:", error)

# c. Print the length using len() and display each element using a loop
print("Total data fields in borrower record:", len(borrower_details))
for field in borrower_details:
    print("Borrower field:", field)