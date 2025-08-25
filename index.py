movies_catalog = {
    "avengers": {
        "show time": "3pm",
        "available seats": 40
    },
    "inxeption": {
        "show time": "4pm",
        "available seats": 30
    }
}

def view_availability():
    for movie, details in movies_catalog.items():
        print(f"{movie.title()} | show time {details['show time']} | available seats {details['available seats']}")
view_availability()

booked_tickets = {}

def book_tickets():
    movie_name = input("Enter movie name")
    if movie_name in movies_catalog:
        print("movie exists")
        quantity = int(input("Enter the numbers of tickets you want to book"))
        available = movies_catalog[movie_name]["available seats"]
        if quantity <= available:
            movies_catalog[movie_name]['available seats'] = available - quantity
            booked_tickets[movie_name] = quantity
        else:
            print("not enough seats available")
    else:
        print('no movie exists')
#book_tickets()

def cancel_ticket():
    movie_name = input("Enter the name of movie whose ticket you want to return or cancel. ")
    if movie_name in booked_tickets:
        qty = int(input("enter the quantity of tickets you want to cancel"))
        if qty <= booked_tickets[movie_name]:
            movies_catalog[movie_name]['available seats'] += qty
            booked_tickets[movie_name] -= qty
            print(f"{qty} tickets for {movie_name} are canceled")
    else:
        print("you dont have book a ticket yet")
#cancel_ticket()
def summary():
  if booked_tickets:
    for movie,qty in booked_tickets.items():
      print(f"{movie} | {qty} tickets.")
#summary()

def main_menu():
  while True:
   print("1.View availability")
   print("2.Book tickets")
   print("3.Cancel tickets")
   print("4.Booked summary")
   print("5.exit")
   choice=input("enter your choice.")
   if choice == "1":
    view_availability()
   elif choice == "2":
    book_tickets()
   elif choice == "3":
    cancel_ticket()
   elif choice == "4":
    summary()
   elif choice == "5":
    print("program stops Good bye!")
    break
   else:
    print("Inavild choice. Select from 1-5.")
main_menu()