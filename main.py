# O(n) time | O(1) space
def bestSeat(seats):
    # check if a subarray of contiguous zeros (more than 3 zeros) exists
    #   if such an array exists, check to see if another one exists
    #   pick the array with the longest contiguous zeros
    #   from this array, 
    #      if this array has odd length, pick the element in the middle. example: len(7) // 2 -> index 3
    #      if the array has even length, pick the element right before the middle. example: (len(6) / 2) + 1  ; len(2) -> index 0
    # if not, return the first 0, if it exists
    # otherwise return -1

    # check if a subarray with more than 1 zero exist

    newSeats = seats[::-1]

    # find the array with the most consecutive zeros
    comfortableSeatsInfo = findSeatsInRow(seats, startFrom="L")
    print(comfortableSeatsInfo)
    
    return comfortableSeatsInfo["mostComfortableSeatIdx"]


# find a subarray with at least two consecutive zeros
def findSeatsInRow(seats, startFrom="L", startFromIdx=0):
    # contains the longest subarray of consecutive zeros
    longestConsecutiveZeros = 0
    countZeros = 0
    # it's easier to track the end index, but we
    # will also compute the start idx of the longest consecutive zeros
    longestConsecutiveZerosEndIdx = -1

    if startFrom not in ["L"]:
        raise Exception("invalid start from value")
    
    step = 1 if startFrom == "L" else -1
    # when starting from left, 0 means 0, 1 means 1, etc.
    # when starting from right, 0 means last, -1 means second to last, etc.
    # so the same interface is used (0-based index) regardless
    # of whether we're starting from left or right
    i = startFromIdx if startFrom == "L" else len(seats)-1-startFromIdx
    
    while True:
        # if starting from left, check if we are out of array bounds
        if startFrom == "L":
            if i == len(seats):
                break
        # if starting from left, check if we are out of array bounds
        else:
            if i == -1:
                break
           
        seat = seats[i]
        
        if seat == 0:
            countZeros += 1
        else:
            # reset zero counter if the current number is not zero
            countZeros = 0
            
        # if the current zero count is strictly greater than the last one,
        # update the last longest zero count to be the current zero count
        # (important: STRICTLY greater, because we're looking for the first 
        #  longest consecutive zero count, not the last)
        if countZeros > longestConsecutiveZeros:
            longestConsecutiveZeros = countZeros
            # this index refers to the index of the last zero
            # of the longest consecutive zeros. for example,
            # this index will always refer to this:
            # [... 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1 ...]
            #                           ^
            #                           |
            #                   longestConsecutiveZerosEndIdx
            longestConsecutiveZerosEndIdx = i

        i += step

    # if there any consecutive zeros at all
    areSeatsAvailable = longestConsecutiveZeros > 0
    # given the end index of the longest consecutive zeros,
    # and the count of how many zeros were there, 
    # compute the start index

    # initialize
    longestConsecutiveZerosStartIdx = -1 
    
    if areSeatsAvailable:
        # traversing array from left to right (normal)
        if startFrom == "L":
            # example:
            #   longestConsecutiveZeros = 5
            #   longestConsecutiveZerosEndIdx = 7
            #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
            #                                ^
            #                                |
            #                      longestConsecutiveZerosEndIdx
            
            # with the formula underneath, we also get:
            #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
            #                    ^
            #                    |
            #        longestConsecutiveZerosStartIdx
            # in our example, this means: 7 - (5 - 1) = 7 - 4 = 3 
            # so the start index of our longest consecutive zeros is 3
            # we do -1 to get the proper index
            longestConsecutiveZerosStartIdx = (longestConsecutiveZerosEndIdx - (longestConsecutiveZeros - 1))
        # traversing array from right to left
        else:
            # example:
            #   longestConsecutiveZeros = 5
            #   longestConsecutiveZerosEndIdx = 7
            #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
            #                    ^
            #                    |
            #         longestConsecutiveZerosEndIdx
            
            # with the formula underneath, we also get:
            #   seats: [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1]
            #                                ^
            #                                |
            #                   longestConsecutiveZerosStartIdx
            longestConsecutiveZerosStartIdx = (longestConsecutiveZerosEndIdx + (longestConsecutiveZeros - 1))
            
            
    # initialize
    mostComfortableSeatIdx = -1

    # thanks to the start index of the longest consecutive zeros,
    # and the actual count of how many zeros were there, 
    # we finally find the "most comfortable seat"
    
    if areSeatsAvailable:
        areSeatsAvailableOdd = longestConsecutiveZeros % 2 != 0
        
        if areSeatsAvailableOdd:
            if startFrom == "L":
                # gets seat right in the middle
                # example: 
                #   sublist: [0, 0, 0, 0, 0]
                #                   ^
                #                   |
                #           mostComfortableSeatIdx
                # also works with:
                #   sublist: [0]
                mostComfortableSeatIdx = longestConsecutiveZerosStartIdx + (longestConsecutiveZeros // 2)
            else:
                mostComfortableSeatIdx = longestConsecutiveZerosStartIdx + (longestConsecutiveZeros // 2)
                
        else:
            # gets seat with lowest index in even-length sublist of consecutive zeros.
            # example: 
            #   sublist: [0, 0, 0, 0]
            #                ^
            #                |
            #          mostComfortableSeatIdx
            # also works with:
            #   sublist: [0, 0]
            if startFrom == "L":
                mostComfortableSeatIdx = longestConsecutiveZerosStartIdx + (int(longestConsecutiveZeros / 2) - 1)
            else:
                mostComfortableSeatIdx = longestConsecutiveZerosStartIdx + (int(longestConsecutiveZeros / 2) + 1)

    
    return {
        "startIdx": longestConsecutiveZerosStartIdx,
        "numConsecutiveSeats": longestConsecutiveZeros,
        "areSeatsAvailable": areSeatsAvailable,
        "mostComfortableSeatIdx": mostComfortableSeatIdx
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

    seatInfo = findSeatsInRow(seatsMatrix[rowIdx])
    
    # there are no seats available in this row
    if not seatInfo["areSeatsAvailable"]:
        # go to the next row (seats)
        takeSeatsHelper(people, seatsMatrix, rowIdx + 1)
    # there is a seat available in this row
    else:
        # take this seat
        takeSeat(seatsMatrix, rowIdx, seatInfo["mostComfortableSeatIdx"])
        # set the first person to have this available and now newly taken seat
        people[0]["seat"] = [rowIdx, seatInfo["mostComfortableSeatIdx"]]
        # move on to the next group of people, while remaining 
        # in the same row (seats)
        takeSeatsHelper(people[1:], seatsMatrix, rowIdx)




# def findSeats(allSeats):



seats1 = [1, 0, 0, 1, 0, 0, 1]
seats2 = [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]

rightSideSeats = [
    # front row
    [0, 0, 1, 1, 0, 0, 0],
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


