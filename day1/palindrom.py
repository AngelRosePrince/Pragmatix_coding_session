class solution:
    def ispalindrome(self,x):
        if x<0:
            return False
            
        temp=x
        reverse=0
        while x>0:
            las=x%10
            reverse=reverse*10+las
            x=x//10
            
        if (temp==reverse):
            return True
        
      