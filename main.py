# find a subarray with at least two consecutive zeros
def findAvailableSeats(seats, startFromIdx=0):
    countAvailableSeats = 0
    # contains the longest subarray of consecutive zeros
    longestConsecutiveAvailableSeats = 0
    # it's easier to track the end index, but we
    # will also compute the start idx of the longest consecutive zeros
    longestConsecutiveAvailableSeatsEndIdx = -1
    
    i = startFromIdx
    step = 1 
    
    while i < len(seats):
           
        seat = seats[i]
        
        if seat == 0:
            countAvailableSeats += 1
        else:
            # reset zero counter if the current number is not zero
            countAvailableSeats = 0
            
        # if the current zero count is strictly greater than the last one,
        # update the last longest zero count to be the current zero count
        # (important: STRICTLY greater, because we're looking for the first 
        #  longest consecutive zero count, not the last)
        if countAvailableSeats > longestConsecutiveAvailableSeats:
            longestConsecutiveAvailableSeats = countAvailableSeats
            # this index refers to the index of the last zero
            # of the longest consecutive zeros. for example,
            # this index will always refer to this:
            # [... 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1 ...]
            #                           ^
            #                           |
            #                   longestConsecutiveAvailableSeatsEndIdx
            longestConsecutiveAvailableSeatsEndIdx = i

        i += step

    # if there any consecutive zeros at all
    areSeatsAvailable = longestConsecutiveAvailableSeats > 0
    # given the end index of the longest consecutive zeros,
    # and the count of how many zeros were there, 
    # compute the start index

    # initialize
    longestConsecutiveAvailableSeatsStartIdx = -1 
    
    if areSeatsAvailable:
        # example:
        #   longestConsecutiveAvailableSeats = 5
        #   longestConsecutiveAvailableSeatsEndIdx = 7
        #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
        #                                ^
        #                                |
        #                      longestConsecutiveAvailableSeatsEndIdx
        
        # with the formula underneath, we also get:
        #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
        #                    ^
        #                    |
        #        longestConsecutiveAvailableSeatsStartIdx
        # in our example, this means: 7 - (5 - 1) = 7 - 4 = 3 
        # so the start index of our longest consecutive zeros is 3
        # we do -1 to get the proper index
        longestConsecutiveAvailableSeatsStartIdx = (longestConsecutiveAvailableSeatsEndIdx - (longestConsecutiveAvailableSeats - 1))
            
            
    # initialize
    mostComfortableSeatIdx = -1

    # thanks to the start index of the longest consecutive zeros,
    # and the actual count of how many zeros were there, 
    # we finally find the "most comfortable seat"
    
    if areSeatsAvailable:
        areSeatsAvailableOdd = longestConsecutiveAvailableSeats % 2 != 0
        
        # initialize
        firstLeftTakenSeatIdx = -1
        firstRightTakenSeatIdx = -1

        if areSeatsAvailableOdd:
            # gets seat right in the middle
            # example: 
            #   sublist: [0, 0, 0, 0, 0]
            #                   ^
            #                   |
            #           mostComfortableSeatIdx
            # also works with:
            #   sublist: [0]
            mostComfortableSeatIdx = longestConsecutiveAvailableSeatsStartIdx + (longestConsecutiveAvailableSeats // 2)
            # firstLeftTakenSeatIdx = longestConsecutiveAvailableSeatsStartIdx + 
            # fir = 
                
        else:
            # gets seat with lowest index in even-length sublist of consecutive zeros.
            # example: 
            #   sublist: [0, 0, 0, 0]
            #                ^
            #                |
            #          mostComfortableSeatIdx
            # also works with:
            #   sublist: [0, 0]
            mostComfortableSeatIdx = longestConsecutiveAvailableSeatsStartIdx + (int(longestConsecutiveAvailableSeats / 2) - 1)
       
    
    return {
        # start is included
        "startIdx": longestConsecutiveAvailableSeatsStartIdx,
        # end is excluded
        "endIdx": longestConsecutiveAvailableSeatsEndIdx+1,
        "numConsecutive": longestConsecutiveAvailableSeats,
        "isAvailable": areSeatsAvailable,
        "mostComfortableIdx": mostComfortableSeatIdx
    } 


def takeSeat(matrix, rowIdx, colIdx):
    matrix[rowIdx][colIdx] = 1


# 
def takeSeats(people, seatsMatrix):
    return takeSeatsHelper(people, seatsMatrix, 0)


def takeSeatsHelper(people, seatsMatrix, rowIdx):
    # base case:
    # there are no more people or 
    # there's no seat available
    if rowIdx >= len(seatsMatrix) or len(people) <= 0:
        return

    seatInfo = findAvailableSeats(seatsMatrix[rowIdx])
    print(seatInfo)
    
    # there are no seats available in this row
    if not seatInfo["isAvailable"]:
        # go to the next row (seats)
        takeSeatsHelper(people, seatsMatrix, rowIdx + 1)
    # there is a seat available in this row
    else:
        # take this seat
        takeSeat(seatsMatrix, rowIdx, seatInfo["mostComfortableIdx"])
        # set the first person to have this available and now newly taken seat
        people[0]["seat"] = [rowIdx, seatInfo["mostComfortableIdx"]]
        # move on to the next group of people, while remaining 
        # in the same row (seats)
        takeSeatsHelper(people[1:], seatsMatrix, rowIdx)




# def findSeats(allSeats):



seats1 = [1, 0, 0, 1, 0, 0, 1]
seats2 = [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]

rightSideSeats = [
    # front row
    [0, 1, 1, 1, 1, 0, 0],
    [0, 1, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1],
    [1, 1, 0, 1, 0, 0, 1],
    # last row
    [1, 0, 1, 0, 0, 0, 1]
]

people = [
    {"id": 1, "name": "Giuseppe"},
    {"id": 2, "name": "Maria"},
    {"id": 3, "name": "John"},
    {"id": 4, "name": "Marylin"},
    {"id": 5, "name": "Philip"},
    {"id": 6, "name": "Rosary"},
    {"id": 7, "name": "Angiolina"},
    {"id": 8, "name": "Bob"},
    {"id": 9, "name": "Conrad"},
    {"id": 10, "name": "Karolin"},
]

# print(bestSeat(seats2))

takeSeats(people, rightSideSeats)

for seat in rightSideSeats:
    print(seat)
print()
for person in people:
    print(person)


