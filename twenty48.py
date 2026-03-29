#!/usr/bin/env python3
"""twenty48 - 2048 game."""
import sys,argparse,json,random,copy
def new_board():
    b=[[0]*4 for _ in range(4)]
    add_tile(b);add_tile(b)
    return b
def add_tile(b):
    empty=[(r,c) for r in range(4) for c in range(4) if b[r][c]==0]
    if empty:r,c=random.choice(empty);b[r][c]=random.choice([2,2,2,2,2,2,2,2,2,4])
def slide(row):
    tiles=[x for x in row if x];merged=[];skip=False
    for i in range(len(tiles)):
        if skip:skip=False;continue
        if i+1<len(tiles) and tiles[i]==tiles[i+1]:merged.append(tiles[i]*2);skip=True
        else:merged.append(tiles[i])
    return merged+[0]*(4-len(merged))
def move(b,d):
    old=copy.deepcopy(b)
    if d=="left":
        for r in range(4):b[r]=slide(b[r])
    elif d=="right":
        for r in range(4):b[r]=slide(b[r][::-1])[::-1]
    elif d=="up":
        for c in range(4):col=slide([b[r][c] for r in range(4)])
        for c in range(4):
            col=slide([b[r][c] for r in range(4)])
            for r in range(4):b[r][c]=col[r]
    elif d=="down":
        for c in range(4):
            col=slide([b[r][c] for r in range(3,-1,-1)])[::-1]
            for r in range(4):b[r][c]=col[r]
    return b!=old
def max_tile(b):return max(max(row) for row in b)
def main():
    p=argparse.ArgumentParser(description="2048 game")
    p.add_argument("--games",type=int,default=10);p.add_argument("--strategy",choices=["random","corner"],default="corner")
    args=p.parse_args()
    results=[]
    for _ in range(args.games):
        b=new_board();moves=0
        dirs=["left","down","right","up"] if args.strategy=="corner" else ["left","right","up","down"]
        while True:
            moved=False
            for d in(dirs if args.strategy=="corner" else [random.choice(dirs)]):
                if move(b,d):add_tile(b);moves+=1;moved=True;break
            if not moved:break
        results.append({"max_tile":max_tile(b),"moves":moves})
    avg_max=round(sum(r["max_tile"] for r in results)/len(results))
    print(json.dumps({"games":args.games,"strategy":args.strategy,"avg_max_tile":avg_max,"best":max(r["max_tile"] for r in results),"results":results[:5]},indent=2))
if __name__=="__main__":main()
