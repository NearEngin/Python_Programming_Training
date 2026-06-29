class Solution(object):
    def Logistics(self, weights, d):

        left = 1
        right = max(weights)

        while left <= right:

            mid = (left + right) // 2

            days = 0

            for weight in weights:
                days += (weight + mid - 1) // mid

            if days <= d:
                right = mid - 1
            else:
                left = mid + 1

        return left
    
