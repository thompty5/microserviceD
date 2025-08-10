# microserviceD
Microservice D for myBookNook

This microservice acts as a server using ZeroMQ to communicate with the main program. It receives an ISBN and gets the author of the book. It then creates a list of up to 10 other books by the same author and returns the list to the main program.