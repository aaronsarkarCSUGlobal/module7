# Module 7: Critical Thinking
# October 26, 2025

# Dictionary for room number key value pairs
# "Course Number": Room Number
room_Number = {"CSC101":3004, "CSC102":4501, "CSC103":6755, "NET110":1244, "COM241":1411}

# Dictionary for instructor key value pairs
# "Course Number":"Instructor"
instructors = {"CSC101":"Haynes", "CSC102":"Alvarado", "CSC103":"Rich", "NET110":"Burke", "COM241":"Lee"}

# Dictionary for meeting time key value pairs
# "Course Number":"Meeting Time"
meeting_Time = {"CSC101":"8:00 am", "CSC102":"9:00 am", "CSC103":"10:00 am", "NET110":"11:00 am", "COM241":"1:00 pm"}

# ask the user to enter a course number 
course_Number = input("Enter a course nunber: ")

# check if the course number is on the list
if course_Number in room_Number:
    print(f"Course Number: {course_Number}") # print the course number
    print(f"Room Number: {room_Number[course_Number]}") # print the room number 
    print(f"Instructor: {instructors[course_Number]}") # print the instructor
    print(f"Meeting Time: {meeting_Time[course_Number]}") # print the meeting time
else: # if the course isn't there let the user know
    print("The course number isn't on the list") # print the course isn't on the list
