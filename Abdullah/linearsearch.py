import time
import numpy as np
import matplotlib.pyplot as plt
def LinearSearch(a,key):
 for i in range(len(a)):
     if a[i]==key:
      return i
a=[13,14,35,46,57,68,79]
print("Array elements are:,a")
k=int(input("Enter the key element to search:"))
start= time.time()
pos=LinearSearch(a,k)
end=time.time()
if pos== -1:
   printr("Search unsccessful")
else:
   print("Search sucessful,key found at position:",pos+1)
   element=np.array([i*1000 for i in range(1,10)])
   times=[]
   for n in element:
     arr=np.randam.randint(1000,size=n)
     key= -1# worst case(not present) 
     start= time.time()
     LinearSearch(arr,key)
     end= time.time() 
     times.append(end-start)
   print("LinearSearch sorted{n}elements in{end-start:.6f}s")
plt.plot(elements,times,marker='0'label="LinearSearch")  
plt.xlable("List Length")
plt.ylable("Time(seconds)") 
plt.title("Time complexity of Linear Search")
plt.grid()
plt.legend()
plt.show()
   