total_seats=350
remaining_seats=total_seats
rejected_bookings=0
total_bookings=0
total_tickets_sold=0
found=True
ages=[]
while found:
    try :
      ticket_booking=int(input("enter tickets to book (1-15)(0 to exit) :"))
    except ValueError:
      print("invalid input - must enter number")
      continue
    if ticket_booking == 0:
        print(f"Final Report: Total Bookings: {total_bookings}, Total Tickets Sold: {total_tickets_sold}, Rejected Bookings: {rejected_bookings}, Remaining Seats: {remaining_seats} seats")
        found=False
    elif ticket_booking <0 or ticket_booking>  15:
        print("invalid number - enter numbers from  1 to 15")
        continue
    elif remaining_seats<ticket_booking or remaining_seats==0:
        print("Booking cancled - Insufficient seats")
        rejected_bookings+=1
    elif  ticket_booking >= 1 and ticket_booking <= 15:
        current_booking_rejected=False
        ages.clear()
        for i in range(1,ticket_booking+1):
          while True:
            try :
              age=int(input(f"Enter age for ticket {i} :"))
              ages.append(age)
              break
            except ValueError:
              print("invalid input - must enter number")
            
        for age in ages:
            if age <12:
                current_booking_rejected=True
        if current_booking_rejected:
            rejected_bookings+=1
            print("BOOKING REJECTED - Age restriction ")
        else:
            total_bookings+=1
            total_tickets_sold+=ticket_booking
            remaining_seats-=ticket_booking
            print(f"BOOKING CONFIRMED - {ticket_booking} tickets")