import copy
import time
import os

cellSize = 1

clearDisplay = False
historyLen = 4
contRecursion = False
stepMode = False
stepTime = 0.1
board = []
fle = open('init.txt','r')
fle = fle.readlines()
for x in fle:
	buffer = []
	for y in x[:len(x)-1]:
		if y == "0":
			buffer.append(False)
		else:
			buffer.append(True)
	board.append(buffer)

h,w = len(board), len(board[0])

def display():
	for x in board:
		buffer = ""
		for y in x:
			if y == True:
				buffer += "⬜"
			else:
				buffer += "⬛"
		print(buffer)

#function to check total cells nearby a cell
def checkNear(xPos,yPos):
	count = 0
	if xPos>0:
		if board[xPos-1][yPos] == True:
			count += 1
		if yPos >0:
			if board[xPos-1][yPos-1] == True:
				count += 1
		if yPos < w-1:
			if board[xPos-1][yPos+1] == True:
				count += 1
	
	if xPos < h-1:
		if board[xPos+1][yPos] == True:
			count += 1
		if yPos >0:
			if board[xPos+1][yPos-1] == True:
				count += 1
			
		if yPos < w-1:
			if board[xPos+1][yPos+1] == True:
				count += 1
				
	if yPos > 0:
		if board[xPos][yPos-1] == True:
			count += 1
	
	if yPos < w-1:
		if board[xPos][yPos+1] == True:
			count += 1
			
	return count

history = [board[:]]

display()

while True:
	if len(board) == 0:
		break
		
	if stepMode == True:
		input()
	else:
		time.sleep(stepTime)
		print()
	#append new so that edges are accounted in cell calculation
	clear = True
	for y in range(0,w):
		if board[0][y] == True:
			clear = False
			break
	if not clear:
		h = h + 1


		board.reverse()
		board.append([False for y in range(0,w)])
		board.reverse()
	
	clear = True	
	for y in range(0,w):
		if board[h-1][y] == True:
			clear = False
			break
	if not clear:
		h = h + 1
		board.append([False for y in range(0,w)])
	
	clear = True	
	for x in range(0,h):
		if board[x][0] == True:
			clear = False
			break
	if not clear:
		w = w + 1
		for x in range(0,h):
			board[x].reverse()
			board[x].append(False)
			board[x].reverse()
		
	clear = True	
	for x in range(0,h):
		if board[x][w-1] == True:
			clear = False
			break
	if not clear:
		w = w + 1
		for x in range(0,h):
			board[x].append(False)
			
    #check cell state and update board
	h = len(board)
	w = len(board[0])
    	
	newBoard =  [[False for y in range(0,w)]for x in range(0,h)]
	
	for x in range(0,h):
		for y in range(0,w):
			c = checkNear(x,y)
			if board[x][y] == True and c == 2 or c == 3:
				newBoard[x][y]=True
			elif board[x][y] == False and c == 3:
				newBoard[x][y] = True
	
	#trim.edges
	#horizontal
	while len(newBoard)>0:
		clear = True
		for y in range(0,w):
			if newBoard[0][y] == True:
				clear = False
				break
		if clear:
			newBoard.pop(0)
		if not clear:
			break
	else:
		break
	
	newBoard.reverse()
	
	while len(newBoard)>0:
		clear = True
		for y in range(0,w):
			if newBoard[0][y] == True:
				clear = False
				break
		if clear:
			newBoard.pop(0)
		if not clear:
			break
	else:
		break
		
	newBoard.reverse()
	
	h = len(newBoard)
	#vertical
	
	while len(newBoard)>0:
		clear = True
		for x in range(0,h):
			if newBoard[x][0] == True:
				clear = False
				break
		if clear:
			for x in range(0,h):
				newBoard[x].pop(0)
		if not clear:
			break		
	else:
		break
					
	for x in range(0,h):
		newBoard[x].reverse()

	while len(newBoard)>0:
		clear = True
		for x in range(0,h):
			if newBoard[x][0] == True:
				clear = False
				break
		if clear:
			for x in range(0,h):
				newBoard[x].pop(0)
		if not clear:
			break
	else:
		break

	for x in range(0,h):
		newBoard[x].reverse()			
	
	board = copy.deepcopy(newBoard)
	
	if len(board) == 0:
		break
	
	h = len(board)
	w = len(board[0])
	
	if clearDisplay:
		os.system('cls')
	display()
	
	if not contRecursion:
		recur = False
		
		for x in range(0,len(history)):
			for y in range(0,len(history)):
				if history[x]==history[y] and x!=y:
					recur = True
					break
			if history[x] == board:
				recur = True
				break
			if recur == True:
				break

		if len(history) < historyLen:
			history.append(copy.deepcopy(board))
			
		elif len(history)==historyLen:
			history.pop(0)
			history.append(copy.deepcopy(board))
			
		if recur == True:
			break

board = copy.deepcopy(newBoard)
if len(board) == 0:
		board = [[False for y in range(0,len(history[len(history)-1][0]))] for x in range(0,len(history[len(history)-1]))]
		while True:
			time.sleep(stepTime)
			display()
			if not contRecursion:
				break
			print()
		print("\nAll cells died:stimulation stopped")
else:	
	print("Recursion detected:stimulation stopped")			