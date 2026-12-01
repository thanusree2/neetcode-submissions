class Solution:
       
            def encode(self, s):
                   # code here
                res=""
                for word in s:
                    res+=str(len(word))+"#"+word
                return res        

            def decode(self, s):
                    res=[]
                    # code here
                    i=0
                    while i<(len(s)):
                        j=i
                        while s[j]!="#":
                            j+=1
                        length=int(s[i:j])
                        word=s[j+1:j+1+length]
                        res.append(word)
                        i=j+1+length
                    return res