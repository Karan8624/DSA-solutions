class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        nibble =  0
        h = list(hamsters)
        h_len  = len(hamsters)
        if h_len == 1:
            if h[0] == 'H':
                return -1
            else:
                return 0
        if (h[0]=='H' and h[1] == 'H') or (h[-1]=='H' and h[-2] == 'H'):
            return -1

        for i in range(h_len):
            if h[i] == 'H':
                if (i !=  0 and h[i-1] == 'n') or (i !=  h_len-1 and h[i+1] == 'n'):
                    continue 
                if (i !=  0 and h[i-1] == 'H') and (i !=  h_len-1 and h[i+1] == 'H'):
                    return -1
                
                if (i !=  0 and h[i-1] == '.') and (i !=  h_len-1 and h[i+1] == '.'):
                    if ( i+2 <= h_len-1 and h[i+2] == 'H'):
                        nibble+=1
                        h[i+1] = 'n'
                        continue
                
                if (i != 0  and h[i-1] == '.'):
                    h[i-1] = 'n'
                    nibble+=1
                    continue
                else:
                    if (i != h_len -1  and h[i+1] == '.'):
                        h[i+1] = 'n'
                        nibble+=1


            
        return nibble


            


                

        