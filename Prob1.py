class Solution:
    def kthSmallest(self, mat: list[list[int]], k: int) -> int:
        #Method 1 - Flatten and sort - TC (n^2logn) and o(n) SC
        # arr = [v for row in matrix for v in row]
        # arr.sort()
        # return arr[k - 1]
        
        # #Method 2 - Flatten and sort - TC (n^2logk) and o(n) SC
        # h = []
        # for row in matrix:
        #     for v in row:
        #         heapq.heappush(h, -v)          # negate the values for a max-heap
        #         if len(h) > k:
        #             heapq.heappop(h)           # remove the largest
        # return -h[0]

        #Method 3 - Ceiling Binary Search for smallest ele which has at least k ele smaller or equal to it.
        #Binary search on the values not indexes here - IMPORTANT

        #TC - O(n*(log(max-min))) - Bin search runs from values of mat[0][0] to mat[-1][-1] which is between min and max, and each time we call count() which runs 2n itself -> n*(log(max-min))
        #SC - O(1)

        #start at top right or bottom left, you have 2 decisions here, other 2 corners both side will be decreasing or increasing here at top right adn bottom left - 1 increases and 1 decreases
        low=mat[0][0] #top right here
        high=mat[-1][-1]
        # 1,5,9
        # 10,11,13
        # 12,13,15
        
        def count(ele):
            r=0  #same top right here too
            c=len(mat)-1
            co=0

            while r<len(mat) and c>=0:
                if mat[r][c]<=ele: #we want at least k ele smaller or equal so iterate accordingly
                    r+=1 #all ele in to the left in row are smaller, so add that to count
                    co+=c+1
                else: #else change col to left in current row
                    c-=1
            return co


        while low<=high:
            mid=low+(high-low)//2
            if count(mid)>=k: #we want the smallest ele that qualifies - ceiling case
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return mid
