#==============================================================================
# Tokens
#==============================================================================
class Token:
    def __init__(self):
        pass

class LPAREN(Token):
    def __init__(self):
        Token.__init__(self)
    def __str__(self):
        return '('
        
class RPAREN(Token):
    def __init__(self):
        Token.__init__(self)
    def __str__(self):
        return ')'

class PLUS_OP(Token):
    def __init__(self):
        Token.__init__(self)
    def __repr__(self):
        return '+'
        
class INT_VAL(Token):
    def __init__(self, val):
        Token.__init__(self)
        self.val = val
    def __str__(self):
        return str(self.val)

#==============================================================================
# Parser
#==============================================================================
class Exception: pass
class S1:
    def __init__(self, xs):
        a,b,c = xs
        self.xs = [a,b,c]
    def __repr__(self):
        a, b, c = self.xs
        return "(SI %s, %s, %s)" % (a,b,c)
class S2:
    def __init__(self, xs):
        a,b,c = xs
        self.xs = [a,b,c]
    def __repr__(self):
        a,b,c = self.xs
        return "(S2 %s, %s, %s)" % (a,b,c)
class S3:
    def __init__(self, xs):
        a,b,c = xs
        self.xs = [a,b,c]
    def __repr__(self):
        a,b,c = self.xs
        return "(S3 %s, %s, %s)" % (a,b,c)
class S4:
    def __init__(self, x):
        self.x = x
    def __repr__(self):
        return "(S4 %s)" % self.x
class T1:
    def __init__(self, x):
        self.x = x
    def __repr__(self):
        return "(T1 %s)" % self.x
class T2:
    def __init__(self, x):
        self.x = x
    def __repr__(self):
        return "(T2 %s)" % self.x

xxxxx = 0
def S(tokens):

    if len(tokens) == 0: return []
    
    try:
        # S -> ( S )
        print "Trying S rule 1 ...", sss(tokens)
        b = len(tokens)>=3 \
            and isinstance(tokens[0], LPAREN) \
            and isinstance(tokens[-1], RPAREN)
        print "b:", b
        if b:
            #return [tokens[0], S(tokens[1:-1]), tokens[-1]]        
            return S1(tokens[0], S(tokens[1:-1]), tokens[-1])        
    except:
        print "Not S rule 1 ..."
        pass
    
    try:
        # S -> 0 + S
        print "Trying S rule 2 ...", sss(tokens)
        b = isinstance(tokens[0], INT_VAL) and tokens[0].val==0 \
                and isinstance(tokens[1], PLUS_OP)
        print "b:", b
        if b:
            #return [tokens[0], tokens[1], S(tokens[2:])]
            return S2(tokens[0], tokens[1], S(tokens[2:]))
    except:
        print "Not S rule 2 ..."
        pass
    
    try:
        # S -> 1 + S
        print "Trying S rule 3 ...", sss(tokens)
        b = len(tokens)>=3 \
            and isinstance(tokens[0], INT_VAL) \
            and tokens[0].val==1 \
            and isinstance(tokens[1], PLUS_OP)
        print "b:", b
        if b:
            #return [tokens[0], tokens[1], S(tokens[2:])]
            return S3(tokens[0], tokens[1], S(tokens[2:]))
    except:
        print "Not S rule 3 ..."
        if xxxxx == 1:
            raise
        pass

    try:
        print "Trying S rule 4 ..."
        #return T(tokens)
        return S4(T(tokens))
    except:
        print "Not S rule 4 ..."
        pass

    raise Exception()


def T(tokens):
    global xxxxx
    if len(tokens) == 0: return []

    try:
        # T -> 2
        print "Trying T rule 1 ...", sss(tokens)
        b = len(tokens) == 1 \
            and isinstance(tokens[0], INT_VAL) \
            and tokens[0].val==2
        print "b:", b
        if b:
            #return [tokens[0]]
            x = T1(tokens[0])
            xxxxx = 1
            print "x:", x
            return x
    except:
        print "Not T rule 1 ..."
        pass
    
    try:
        # T -> 3
        print "Trying T rule 2 ...", sss(tokens)
        b = lens(tokens) == 1 \
            and isinstance(tokens[0], INT_VAL) \
            and tokens[0].val==3
        print "b:", b
        if b:
            #return [tokens[0]]
            return T2(tokens[0])
    except:
        print "Not T rule 2 ..."
        pass

    raise Exception()

def sss(xs):
    if isinstance(xs, list):
        return '[%s]' % ','.join(['%s' % sss(_) for _ in xs])
    else:
        return str(xs)

tokens = [INT_VAL(0),
          PLUS_OP(),
          LPAREN(),
          INT_VAL(1), PLUS_OP(), INT_VAL(2),
          RPAREN()]
tokens = [INT_VAL(2),
          ]
print sss(tokens)
print sss(S(tokens))
