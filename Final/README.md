Problem 1: Ski Run

For this problem, I treat the mountain as a graph where each cell is a point. The main idea behind this problem is understanding that in order to find the longest possible run from where you are standing, you only need to know the longest run from each of the lower spots adjacent to you. You then pick the best one, then add 1 for the stop get there.

Each of the cells is stored as an (altitude,position) pair and then ordered from lowest to highest using the sort method. The key is to start with the smallest altitude, determine the longest run from that cell, and write it down. Then, move to the next smallest cell and do the same thing. If there are no lower numbers, then the run is zero from that cell. This method uses the bottom-up tabulation approach. Since the ski run can only move to a location strictly less than the current cell, we will always know the longest run of any of the possible adjacent cells. The program simply looks up the longest run of each of its neighbors that is strictly less than it, instead of retracing all of the steps. By the time we get to the highest altitude we will know which starting point has the longest run.

The longest runs at each point are stored in a list called steps. Also, I use a variable called longest to keep track of the longest run thus far as the program runs. When the program is done running, it will print longest, which is the answer

Problem 2:

Problem 3:
