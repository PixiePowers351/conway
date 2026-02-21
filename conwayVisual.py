import copy
import time
import os
import pygame
import keyboard

cellSize = 5
stepC = 0
historyLen = 4
contRecursion = True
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
xOffset,yOffset = 50,50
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

(width, height) = (700,700)
screen = pygame.display.set_mode((width, height))

bg = (0,0,0)
screen.fill(bg)

def display():
	screen.fill(bg)
	time.sleep(stepTime)
	for x in range(0,h):
		for y in range(0,w):
			if board[x][y] == True and yOffset+(y*cellSize) <= width and xOffset+(x*cellSize) <= height:
				pygame.draw.rect(screen, (255,255,255), pygame.Rect(yOffset+(y*cellSize), xOffset+(x*cellSize), cellSize, cellSize))
	pygame.display.flip()

pygame.display.set_caption("Conway's game of life")
screen.fill(bg)

xOffset = (height / 2) - len(board)*cellSize
yOffset = (width / 2) - len(board[0])*cellSize

	#trim.edges
	#horizontal
while len(board)>0:
	clear = True
	for y in range(0,w):
		if board[0][y] == True:
			clear = False
			break
	if clear:
		board.pop(0)
	if not clear:
		break

board.reverse()

while len(board)>0:
	clear = True
	for y in range(0,w):
		if board[0][y] == True:
			clear = False
			break
	if clear:
		board.pop(0)
	if not clear:
		break
	
board.reverse()

h = len(board)
#vertical

while len(board)>0:
	clear = True
	for x in range(0,h):
		if board[x][0] == True:
			clear = False
			break
	if clear:
		for x in range(0,h):
			board[x].pop(0)
	if not clear:
		break		
				
for x in range(0,h):
	board[x].reverse()

while len(board)>0:
	clear = True
	for x in range(0,h):
		if board[x][0] == True:
			clear = False
			break
	if clear:
		for x in range(0,h):
			board[x].pop(0)
	if not clear:
		break

for x in range(0,h):
	board[x].reverse()	

h = len(board)
w = len(board[0])
display()
pygame.display.flip()

while True:
	l = pygame.event.get()
	if keyboard.is_pressed("esc") or (pygame.QUIT) in l:
		quit()
	if keyboard.is_pressed("up"):
		xOffset += cellSize
	if keyboard.is_pressed("down"):
		xOffset -= cellSize
	if keyboard.is_pressed("left"):
		yOffset += cellSize
	if keyboard.is_pressed("right"):
		yOffset -= cellSize
	if keyboard.is_pressed("+"):
		cellSize += 1
	if keyboard.is_pressed("-"):
		cellSize -= 1

	if len(board) == 0:
		break
	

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
	m = 0
	while len(newBoard)>0:
		clear = True
		for y in range(0,w):
			if newBoard[0][y] == True:
				clear = False
				break
		if clear:
			newBoard.pop(0)
			m = m + 1
		if not clear:
			if m == 0:
				xOffset -= cellSize
			elif m > 1:
				xOffset += (cellSize*(m-1))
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
	
	m = 0
	while len(newBoard)>0:
		clear = True
		for x in range(0,h):
			if newBoard[x][0] == True:
				clear = False
				break
		if clear:
			for x in range(0,h):
				newBoard[x].pop(0)
			m = m + 1
		if not clear:
			if m == 0:
				yOffset -= cellSize
			elif m > 1:
				yOffset += (cellSize*(m-1))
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
	
	stepC += 1

board = copy.deepcopy(newBoard)

if len(board) == 0:
		board = [[False for y in range(0,len(history[len(history)-1][0]))] for x in range(0,len(history[len(history)-1]))]
		while True:
			display()
			if not contRecursion:
				break
			print()
		print("\nAll cells died:stimulation stopped")
else:	
	print("Recursion detected:stimulation stopped")		