# myBookNook Microservice D
# This microservice retrieves other books from the author of a specified book

from isbnlib import meta, goom
import zmq

# Parse the author from a Google Books dictionary
def parse_author(book_info):
    book_author = book_info["Authors"][0]
    return book_author

# Parse the isbn and title from a Google Books dictionary
def parse_book_info(book_info):
    cur_isbn = book_info["ISBN-13"]
    title = book_info["Title"]
    return cur_isbn, title

# Gets up to 10 other books written by the author, excluding the current book
def get_authors_books(passed_isbn):
    book_info = meta(passed_isbn)
    cur_author = parse_author(book_info)
    cur_isbn, cur_title = parse_book_info(book_info)
    other_books = goom(cur_author)
    isbn_list = {}
    index = 0
    while len(isbn_list) < 10 and len(other_books) > index:
        new_isbn, new_title = parse_book_info(other_books[index])
        if (new_isbn != cur_isbn and new_title != cur_title
            and new_isbn not in isbn_list.keys() and new_title not in isbn_list.values()):
            isbn_list[new_isbn] = new_title
        index += 1
    return cur_author, isbn_list


# Establish a socket to receive client connections
context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5558")

while True:
    isbn = socket.recv_string()
    print(f"Received request from the client: {isbn}")
    if isbn == "Q":
        print("Ending connection.")
        break
    else:
        author, isbn_dict = get_authors_books(isbn)
        socket.send_string(author)
        reply = socket.recv_string()
        print(f"Received reply from the client: {reply}")
        socket.send_json(isbn_dict)

context.destroy()
