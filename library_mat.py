import matplotlib.pyplot as mp
import numpy as np

# print(mp.__version__)
### data points plotted in (raw curve lines) format
# xpoints = np.array([0,6])
# ypoints = np.array([0,250])

# mp.plot()
# mp.show()


# ypoints = np.array([3,8,4,19])

# # mp.plot(ypoints,marker = "o")
# mp.plot(ypoints, linestyle = "dotted",marker = "o")
# mp.show()

# x = np.array([80,85,90,100,105,110,115,112])
# y = np.array([240,250,260,270,280,290,300,310])
# # mp.plot(x,y,linestyle = "dotted",marker ="o")
# mp.plot(x,y)
# mp.xlabel("average pulse rate")
# mp.ylabel("Calorie burnage")

# mp.grid()
# mp.show()

### data points plotted in the  (Histogram) format
# x= np.array(["A","B","C","D"])
# y = np.array([3,8,1,10])

# mp.bar(x,y)
# mp.show()

### data points plotted in the (pie chart) format
y = np.array([35,25,20,15])
mylabels = ["apples","bananas","cherries","dates"]
mycolors = ["black","hotpink","blue","#1FA915"]

mp.pie(y,labels = mylabels,colors= mycolors)
mp.show()