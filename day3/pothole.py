class bikeandpath:
 n=4
 def findpath(self,maze,row,col,path):
     if row<0 or col<0 or row>=self.n or col>=self.n:
         return False
     if maze[row][col]==0:
         return False
     if row==self.n-1 and col==self.n-1:
         print(path)
         return True
     maze[row][col]=0
#down
     if self.findpath(maze,row+1,col,path+"D"):
         return True
     if self.findpath(maze,row,col+1,path+"R"):
         return True
     maze[row][col]=1
     return False

maze=[[1,0,0,0],
      [1,1,0,1],
      [0,1,0,0],
      [1,1,1,1]
      ]
o = bikeandpath()
o.findpath(maze, 0, 0, "")