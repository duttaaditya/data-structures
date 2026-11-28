'''
Given the names and grades for each student in a class of  students, store them in a nested list and print the name(s) of any student(s) having the second lowest grade.

Note: If there are multiple students with the second lowest grade, order their names alphabetically and print each name on a new line.

Example

The ordered list of scores is , so the second lowest score is . There are two students with that score: . Ordered alphabetically, the names are printed as:

alpha
beta
Input Format

The first line contains an integer, , the number of students.
The  subsequent lines describe each student over  lines.
- The first line contains a student's name.
- The second line contains their grade.

Constraints

There will always be one or more students having the second lowest grade.
Output Format

Print the name(s) of any student(s) having the second lowest grade in. If there are multiple students, order their names alphabetically and print each one on a new line.

Sample Input 0

5
Harry
37.21
Berry
37.21
Tina
37.2
Akriti
41
Harsh
39
Sample Output 0

Berry
Harry
Explanation 0

There are  students in this class whose names and grades are assembled to build the following list:

python students = [['Harry', 37.21], ['Berry', 37.21], ['Tina', 37.2], ['Akriti', 41], ['Harsh', 39]]

The lowest grade of  belongs to Tina. The second lowest grade of  belongs to both Harry and Berry, so we order their names alphabetically and print each name on a new line.
'''


import math
if __name__ == '__main__':
    scores_list = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        scores_list.append([name,score])
    
    def get_2min_score(scores_list):
        if len(scores_list) == 1:
            return scores_list[0][1], None
        lowest = math.inf
        sec_lowest = math.inf
        for name_score in scores_list:
            score = name_score[1]
            if score < lowest:
                sec_lowest = lowest
                lowest = score
            elif score < sec_lowest and score != lowest:
                sec_lowest = score
        return lowest, sec_lowest
    lowest, sec_lowest = get_2min_score(scores_list)

    names = []
    for name_score in scores_list:
        if name_score[1] == sec_lowest:
            names.append(name_score[0])
    
    def quick_sort(arr):
        # Base case: lists with 0 or 1 element are already sorted
        if len(arr) <= 1:
            return arr

        # Choose the middle element as the pivot
        pivot = arr[len(arr) // 2]

        # Partition elements into three sub-lists
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        # Recursively sort left and right, then combine
        return quick_sort(left) + middle + quick_sort(right)
        
    sorted_arr = quick_sort(names)
    # sorted_arr = sorted(names)
    for a in sorted_arr:
        print(a)