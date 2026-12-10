The outputs for each of the examples is written into its own output txt file. Those files are included in the repo.

Problem 1: The Longest Ski Run

For this problem, I treat the mountain as a graph where each cell is a point. The main idea behind this problem is understanding that in order to find the longest possible run from where you are standing, you only need to know the longest run from each of the lower spots adjacent to you. You then pick the best one, then add 1 for the stop get there.

Each of the cells is stored as an (altitude,position) pair and then ordered from lowest to highest using the sort method. The key is to start with the smallest altitude, determine the longest run from that cell, and write it down. Then, move to the next smallest cell and do the same thing. If there are no lower numbers, then the run is zero from that cell. This method uses the bottom-up tabulation approach. Since the ski run can only move to a location strictly less than the current cell, we will always know the longest run of any of the possible adjacent cells. The program simply looks up the longest run of each of its neighbors that is strictly less than it, instead of retracing all of the steps. By the time we get to the highest altitude we will know which starting point has the longest run.

The longest runs at each point are stored in a list called steps. Also, I use a variable called longest to keep track of the longest run thus far as the program runs. When the program is done running, it will print longest, which is the answer

To run this program:
for i in 1 2 3 4 5 6 7 8; do python3 ski.py < ski_input$i.txt > ski_output$i.txt; done

Problem 2: Save the Village from Flooding

The main idea to solving this problem is to understand that in each time unit, you must fix the largest unfixed crack. Every unfixed crack grows by the same 1 unit per time unit, so the largest crack stays the largest. Fixing it removes the most water right now. It also leaves the remaining cracks as small as they can possibly be, so the water is as low as possible at every time unit. If this choice floods the village, then no other choice could have prevented it. To find the largest crack quickly, I keep the unfixed cracks in my own max heap. I use the max heap that I created for Homework6 (importing running_median.py and heap.py from that homework). Each time unit, I add the cracks that just appeared to the heap, remove the largest one, add the total size of the remaining cracks to the water, and subtract the drain amount, never letting the water go below zero. If the water reaches the threshold, I print FLOOD with the time and water level. If I fix every crack without that happening, I print SAFE and the highest water level reached.

The max heap is the primary data structure used in this problem. Since we are concerned with needing to find the largest crack at a given time, the max heap allows me to find it effortlessly. If I used a plain list, we would need to do a full scan for the largest crack. If I used a sorted list, we would need to shift items over on every insert. Both of those options would be too slow. But, with the max heap, I am able to find the largest crack and add new cracks in O(log n). 

Cracks grow every time unit, and updating every crack in the heap each time would be O(n) work per time unit. So, instead I store _size - time_it_appeared_, which never changes. the current size is that stored value plus the current time. Since everything grows equally, the stored values keep the same order as the real sizes. The heap stays valid without ever being touched, and the biggest stored value is always the biggest real crack.

I never add up all of the unfixed cracks. Instead I keep one variable _total_ and update it each time unit. It adds the size of each new crack, subtracts the fixed crack, and then adds the number of remaining cracks since each just grew by one.

Additionally, when the heap is empty I jump straight to the next arrival time of a new crack. By skipping these empty stretches, I save even more time, especially if there are large gaps in time between cracks.

To run this program:
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do python3 flood.py < flood_$i.txt > flood_output$i.txt; done

Problem 3: Paving the Park Trails

I need to connect every site in the park at the lowest total cost, which means paving the cheapest set of trails that links everything with no loops. A loop would mean paying for a trail that isn't needed, since its two sites are already connected another way. I use Kruskal's algorithm, which is greedy. First, I sort all the trails by cost, using Python's sort(), which is stable, so trails with equal costs stay in the order they appeared in the input. Then I go through them from cheapest to most expensive. For each trail, I ask whether its two sites are already connected through trails I have paved. If they are not, I pave the trail, add its cost to the total, and merge the two groups. If they are, I skip it, because paving it would create a loop. This works because the cheapest trail joining two separate groups is always safe to take. I stop as soon as I have paved one fewer trail than the number of sites, since that is exactly what it takes to connect everything. If I run out of trails before reaching that number, the park can't be fully connected, so I print Cannot connect all sites. A park with one site needs zero trails, so it prints a total cost of 0.

To determine whether two sites are already connected quickly, I wrote my own union-find structure. It is a list called parent with one entry per site, where each site points to another site in its group. A site that points to itself is the root of its group, and every site in a group leads to the same root. The find operation follows the links up to the root. The union operation finds the roots of both sites. If the two roots are the same, both sites are already in the same group, so the trail would create a cycle. I skip it and union returns False. If the roots are different, I attach one root under the other, merging the two groups, and union returns True. A trail from a site to itself is skipped by the same check, since both ends have the same root. A repeated trail between two sites is also skipped, because the first copy considered, which is the cheapest, already connected them.

I made a few choices to keep the program fast. I give each site name a number using a dictionary, so the union-find works with plain list positions instead of strings. I store each trail as a tuple of cost, input position, the two site numbers and its original text, so a single sort() orders everything with ties broken by input order, and I never have to look the text up again. In the union-find, I used path compression, which points sites directly at their root during find so later searches are shorter, and union by size, which attaches the smaller group under the larger one so the chains stay short. Together these make each union-find operation take almost constant time. I also stop as soon as the park is connected, so the remaining trails are never examined. Sorting dominates the running time at O(E log E) for E trails, and the memory used is O(V + E) for V sites and E trails.

To run this program:
for i in 1 2 3 4 5 6 7 8; do python3 park.py < park_input$i.txt > park_output$i.txt; done
