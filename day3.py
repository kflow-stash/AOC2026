input_ = open("data/day3.txt").read().split("\n")

grid_ = {(iy,ix):input_[iy][ix] for iy in range(len(input_)) for ix in range(len(input_[0]))}

locs = [(iy,ix)  for iy, y in enumerate(input_) for ix,x in enumerate(y) if input_[iy][ix]=="#"]


square_count = 0
for loc in locs:
    row_ix,col_ix = loc
    lengths = [loc[1]-col_ix for loc in locs if loc[0]==row_ix and loc[1] > col_ix]
    for len_ in lengths:
        if row_ix + len_ < len(input_) and input_[row_ix][col_ix+len_] == "#" and input_[row_ix+len_][col_ix]=="#" and input_[row_ix+len_][col_ix+len_]=="#":
            square_count+=1
            
print(square_count)

def vec_transform(start_: tuple, vec_:tuple,ix:int):
    next_ = (start_[0] + vec_[0], start_[1] + vec_[1])

    if ix >= 1:
        next_ = (next_[0] + vec_[1], next_[1] - vec_[0])
    if ix >= 2:
        next_ = (next_[0] - vec_[0], next_[1] - vec_[1])
        
    try:
        return grid_[next_]
    except:
        return "."


square_count = 0
for loc in locs:
    row_ix,col_ix = loc
    candidates = [(loc[0]-row_ix,loc[1]-col_ix) for loc in locs if loc[0]<=row_ix and loc[1] > col_ix]
    for cand in candidates:
        found = True
        for ix in range(1,3):
            if vec_transform(loc,cand,ix) != "#":
                found = False
                break
        square_count += 1 if found else 0
        
print( square_count)
            
        