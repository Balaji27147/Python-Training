day1=["a@gmail.com","b@gmail.com","c@gmail.com","a@gmail.com"]
day2=["b@gmail.com","c@gmail.com","d@gmail.com"]
day1_emails=set(day1)
day2_emails=set(day2)
print("Total unique participants in day1 and day 2:",len(day1_emails.union(day2_emails)))
print("The particinats attended both day:",day1_emails&day2_emails)
print("The participants attented one day:",day1_emails-day2_emails)