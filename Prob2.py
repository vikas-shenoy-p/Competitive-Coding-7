class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        # Rooms needed = the most meetings happening at the same moment.
        # A meeting ending at time t and another starting at t do NOT overlap.

        # Method 1 - Brute force: count the overlaps at each start time
        # The busiest moment always happens right when some meeting starts.
        # TC - O(n^2), SC - O(1)
        # res = 0
        # for s, _ in intervals:
        #     count = 0
        #     for s2, e2 in intervals:
        #         if s2 <= s < e2:           # meeting 2 is running at time s
        #             count += 1
        #     res = max(res, count)
        # return res

        # Method 2 - Simulate rooms: sort by start, reuse any room that's free
        # Keep a list of each room's end time; scan it for a free room.
        # TC - O(n^2) (a scan per meeting), SC - O(n)
        # intervals.sort(key=lambda x: x[0])
        # rooms = []                         # rooms[i] = when room i frees up
        # for s, e in intervals:
        #     for i in range(len(rooms)):
        #         if rooms[i] <= s:          # this room is free by the time s starts
        #             rooms[i] = e           # reuse it
        #             break
        #     else:                          # no free room was found (the loop never hit break)
        #         rooms.append(e)            # open a new room
        # return len(rooms)

        # Method 3 - Sort + min-heap of end times
        # Same as Method 2, but instead of scanning every room, the heap gives the room
        # that frees up soonest in O(log n). If even that one isn't free, no room is.
        # TC - O(n log n), SC - O(n)
        intervals.sort(key=lambda x: x[0])     # by start time
        h = []                                 # the end time of each room in use
        for s, e in intervals:
            if h and h[0] <= s:                # the room that frees up soonest is free by now
                heapq.heappop(h)               # reuse it
            heapq.heappush(h, e)               # this meeting takes a room until e
        return len(h)                          # rooms in the heap = rooms needed
