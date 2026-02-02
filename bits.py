# Part 1 goes here!

#custom errors section
class MyException(Exception):
    pass

class DecodeError(MyException):
    pass

class ChunkError(MyException):
    pass

#for bitwise_and function
class MismatchBitsError(MyException):
    pass


#class bitlist
class BitList:
    
    #constructor
    def __init__(self, blist):
        #make sure string only has 0s and 1s
        if any((l != '0') and (l != '1') for l in blist):
            raise ValueError("Format is invalid; does not consist of only 0 and 1")
        #keep as a string, easier to slice
        self.blist = blist
    
    #equality function
    def __eq__(self, other):
        if (self.blist == other.blist):
            return True
        else:
            return False
        
    #from ints method
    @staticmethod 
    def from_ints(*args):
        #check if all the args are integers = 0 or 1
        if any((a != 1) and (a != 0) for a in args):
            #raise a value error
            raise ValueError("Format is invalid; does not consist of only 0 and 1")
        else: 
            #returns a new bit list... convert to string then return
            str_vers = "".join(str(a) for a in args)
            return BitList(str_vers)
    
    #string methods
    def __str__(self):
        return f'{self.blist}'
    
    def __repr__(self):
        return f'{self.blist}'

    #arithetic shifts - don't return but update self.blist
    def arithmetic_shift_left(self):
        #convert to list
        templ = [b for b in self.blist]
        #drop first
        templ = templ[1:]
        #add 0
        templ.append('0')
        #make string
        new = "".join(b for b in templ)
        self.blist = new
    
    def arithmetic_shift_right(self):
        templ = [b for b in self.blist]
        #drop last element
        templ = templ[:-1]
        newstart = [templ[0]]
        comb = newstart + templ
        new = "".join(b for b in comb)
        self.blist = new
        
    #bitwise_and function
    def bitwise_and(self, other):
        #check if lengths are same
        if (len(self.blist) == len(other.blist)):
            #good, convert both to lists
            a = [int(b) for b in self.blist]
            c = [int(b) for b in other.blist]
            #combine to one with multiply & enumerate
            temp = [val * c[i] for i, val in enumerate(a)]
            #to string then return
            new = "".join(str(ch) for ch in temp)
            return BitList(new)
        else: 
            raise MismatchBitsError('Bit Objects are not of equal length')
            
    
    #chunk
    def chunk(self, l):
        if (len(self.blist) % l == 0):
            #good, create list of lists
            templ = [int(b) for b in self.blist]
            #get number of chunks
            tot = len(self.blist) // l
            new = []
            for i in range(tot):
                start = i * l
                end = start + l
                if (end < len(self.blist)):
                    new.append(templ[start:end])
                else:
                    new.append(templ[start:])
                
            return new
            
        else:
            raise ChunkError(f'number of bits can not be evenly split into chunks of size {l}')
            
    def decode(self, t = 'utf-8'):
        #if it's ascii
        if (t == 'us-ascii'):
            #check if divisible by 7 (necessary for ascii)
            ret = ""
            if len(self.blist) % 7 == 0:
                #good, break into equivalent chunks and implement
                num = len(self.blist) // 7
                for i in range(num):
                    start = i * 7
                    end = start + 7
                    part = self.blist[start:end]
                    #decode and add to ret string
                    t = int(part, 2)
                    ret += chr(t)
                return ret
            else: 
                raise DecodeError('number of bits not usable by us-ascii')
        elif (t == 'utf-8'):
            ret = ""
            num = 0
            while num < len(self.blist):
                #implement utf-8 here
                #check for correct leading byte depending on length
                #count number of starting ones
                c = 0
                first = self.blist[num:num+8]
                for i in first:
                    if (i == '1'):
                        c += 1
                    else:
                        break
                
                #remove starting with singular 1
                if c == 1:
                    raise DecodeError('Invalid Leading Byte. Cannot start with just a 1')
                if c == 0:
                    count = 1
                else:
                    count = c
                
                tot = count * 8
                if (len(self.blist) < tot):
                    raise DecodeError("Invalid Leading Bite. Number of starting 1's must match number of bytes")
                
                #break up into bytes - per character
                chunk = self.blist[num:num + tot]
                list_of_bytes = [chunk[b:b+8] for b in range(0, len(chunk), 8)]
                
                #check continuation bytes (starts with 1 0)
                #multi-byte case (don't have to check for 1 byte)
                for i in range(1, count):
                    if ((list_of_bytes[i][0] != '1') or (list_of_bytes[i][1] != '0')):
                        raise DecodeError("Invalid Continuation Byte. Must start with '10' and it doesn't")
                        
                
                #everything is valid, get utf8 value
                #remove continuation and leading byte
                
                #drop continuation byte
                for e in range(1, len(list_of_bytes)):
                    #skip over first
                    temp = list_of_bytes[e]
                    temp = temp[2:]
                    list_of_bytes[e] = temp
                    
                #combine back to string
                #check for 1 byte case
                if count == 1:
                    drop = 1
                else:
                    drop = count + 1
                temp1 = list_of_bytes[0][drop:]
                temp2 = "".join(list_of_bytes[1:])
                #drop leading byte
                combined = temp1 + temp2
                
                #return the produced value
                codepoint = int(combined, 2)
                ret += chr(codepoint)
                
                #iterate to next character
                num  += tot
            return ret
        else: 
            raise ValueError("this encoding is not supported, enter 'utf-8' or 'us-ascii'")
        