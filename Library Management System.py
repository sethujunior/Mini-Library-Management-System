# Maiin Class Resource
class Resource:
    def __init__(self, resource_id, title, year):
        self.resource_id = resource_id
        self.title = title
        self.year = year

    def get_details(self):
        return f"[Resource] ID: {self.resource_id}, Title: {self.title}, Year: {self.year}"


# Subclass Book
class Book(Resource):
    def __init__(self, resource_id, title, year, author, genre):
        super().__init__(resource_id, title, year)
        self.author = author
        self.genre = genre

    def get_details(self):
        return super().get_details() + f", Author: {self.author}, Genre: {self.genre}"


# Subclass Magazine
class Magazine(Resource):
    def __init__(self, resource_id, title, year, issue_number, publication_date):
        super().__init__(resource_id, title, year)
        self.issue_number = issue_number
        self.publication_date = publication_date

    def get_details(self):
        return super().get_details() + f", Issue: {self.issue_number}, Published: {self.publication_date}"


# Subclass DVD
class DVD(Resource):
    def __init__(self, resource_id, title, year, director, duration):
        super().__init__(resource_id, title, year)
        self.director = director
        self.duration = duration

    def get_details(self):
        return super().get_details() + f", Director: {self.director}, Duration: {self.duration} mins"


# Subclass DigitalMedia
class DigitalMedia(Resource):
    def __init__(self, resource_id, title, year, file_format, access_link):
        super().__init__(resource_id, title, year)
        self.file_format = file_format
        self.access_link = access_link

    def get_details(self):
        return super().get_details() + f", Format: {self.file_format}, Link: {self.access_link}"


# Base Class User
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def get_details(self):
        return f"[User] ID: {self.user_id}, Name: {self.name}, Email: {self.email}"


# Subclass Student
class Student(User):
    def __init__(self, user_id, name, email, student_id, course):
        super().__init__(user_id, name, email)
        self.student_id = student_id
        self.course = course

    def get_details(self):
        return super().get_details() + f", StudentID: {self.student_id}, Course: {self.course}"


# Subclass Staff
class Staff(User):
    def __init__(self, user_id, name, email, staff_id, department):
        super().__init__(user_id, name, email)
        self.staff_id = staff_id
        self.department = department

    def get_details(self):
        return super().get_details() + f", StaffID: {self.staff_id}, Department: {self.department}"

# Main function for testing
def main():
    # Create Resource objects
    book = Book(1, "Python Programming", 2021, "John Smith", "Education")
    magazine = Magazine(2, "Tech Monthly", 2023, "45", "July 2023")
    dvd = DVD(3, "Inception", 2010, "Christopher Nolan", 148)
    digital = DigitalMedia(4, "AI Research Paper", 2025, "PDF", "www.library.com/ai-paper")

    # Create User objects
    student = Student(101, "Alice Johnson", "alice@cput.ac.za", "S12345", "Computer Science")
    staff = Staff(201, "Mr. Brown", "brown@cput.ac.za", "T98765", "Library")

    # Print details
    print(book.get_details())
    print(magazine.get_details())
    print(dvd.get_details())
    print(digital.get_details())
    print(student.get_details())
    print(staff.get_details())

    # Run the program
if __name__ == "__main__":
    main()
